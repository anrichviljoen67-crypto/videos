"""Posting for HUSHBLADE only.  python3 tools/post.py check|draft|publish|status N
check   shows the accounts and posts left this month (changes nothing)
draft   uploads the film and makes private drafts
publish makes it public, once per account; epN/post.json remembers what was sent, so nothing goes out twice
status  shows each post and its link
Keys are added by the environment's network secrets; they are never in this file."""
import base64,datetime,json,os,re,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
ORG="6b338cf39dcbf084f83364b2"
BUF={"instagram":("6b338ee7ff36e1dda226f03b","hushblade1"),"facebook":("6b338f16ff36e1dda226f216","Hushblade")}
PUB={"tiktok":("tiktok--000zxJO2n9KU1vX3UcnPb8VZpyAIzJUFxpL","hushblade1"),"youtube":("youtube-UC-Z2eZs_YjPvb6f2HdVJSoA","HUSHBLADE")}
FREE=15   # Publora Starter: posts a month. Set to None after an upgrade.
def curl(a,d=None):
    r=subprocess.run(["curl","-sS","-m","50"]+a+(["--data-binary","@-"] if d is not None else []),input=json.dumps(d).encode() if d is not None else None,capture_output=True)
    return r.stdout.decode()+r.stderr.decode()
def pub(m,p,d=None): return json.loads(curl(["-X",m,"https://api.publora.com/api/v1/"+p,"-H","Content-Type: application/json"],d))
def buf(q,v): return json.loads(curl(["https://api.buffer.com","-H","Content-Type: application/json"],{"query":q,"variables":v}))
now=lambda:datetime.datetime.now(datetime.timezone.utc)

def check():
    ch={c["id"]:c["name"] for c in buf("query($i:ChannelsInput!){channels(input:$i){id name service}}",{"i":{"organizationId":ORG}})["data"]["channels"]}
    cn={c["platformId"]:(c["username"],c["tokenStatus"]) for c in pub("GET","platform-connections")["connections"]}
    ok=True
    for n,(i,name) in BUF.items(): good=ch.get(i)==name; ok&=good; print(n,name,"OK" if good else "WRONG OR MISSING")
    for n,(i,name) in PUB.items(): good=cn.get(i)==(name,"valid"); ok&=good; print(n,name,"OK" if good else f"WRONG OR MISSING {cn.get(i)}")
    ps=pub("GET","list-posts?limit=100")["posts"]; m=now().strftime("%Y-%m"); used=sum(p["createdAt"].startswith(m) and p["status"]!="draft" for p in ps)
    print("Publora posts this calendar month:",used,"of",FREE,"(their billing month may start on another day)")
    return ok

def main():
    cmd=sys.argv[1]
    if cmd=="check": sys.exit(0 if check() else 1)
    N=int(sys.argv[2]); D=ROOT/f"ep{N}/out"; SF=ROOT/f"ep{N}/post.json"
    st=json.loads(SF.read_text()) if SF.exists() else {}
    save=lambda:SF.write_text(json.dumps(st,indent=1,ensure_ascii=False)+"\n")
    sec=re.search(rf"^## Episode {N} post\n(.*?)(?=^## |\Z)",(ROOT/"ACCOUNTS.md").read_text(),re.S|re.M)[1]
    TITLE=re.search(r"\*\*YouTube title:\*\* (.+)",sec)[1].strip(); CAP=re.search(r"\*\*Caption:\*\* (.+)",sec)[1].strip()
    assert len(TITLE)<=100,"title too long"; assert f"Ep {N}" in TITLE,"title has the wrong episode number"
    F=D/f"HUSHBLADE-ep{N}-post.mp4"; T=D/f"HUSHBLADE-ep{N}-tiktok.mp4"; NAME=f"HUSHBLADE-ep{N}.mp4"
    if cmd=="draft":
        if not check(): sys.exit("accounts do not match, nothing uploaded")
        print(TITLE);print(CAP)
        if "asset" not in st:
            b=lambda s:base64.b64encode(s.encode()).decode()
            r=subprocess.run(["curl","-sS","-m","200","-X","POST","https://uploads.buffer.com/uploads","-H","Tus-Resumable: 1.0.0","-H",f"Upload-Length: {F.stat().st_size}","-H",f"Upload-Metadata: filename {b(NAME)},organizationId {b(ORG)}","-H","Content-Type: application/offset+octet-stream","-H","Expect:","--data-binary",f"@{F}"],capture_output=True).stdout.decode()
            print(r[:500]); st["asset"]=json.loads(r)["id"]; save()
        S={"tiktok":{"viewerSetting":"PUBLIC_TO_EVERYONE","allowComments":True,"allowDuet":False,"allowStitch":False,"commercialContent":False,"brandOrganic":False,"brandedContent":False,"aiGenerated":True},
           "youtube":{"privacy":"public","title":TITLE,"categoryId":"1","madeForKids":False,"aiGenerated":True}}
        for n,(p,_) in PUB.items():
            if n in st.get("drafts",{}): continue
            r=pub("POST","create-post",{"content":CAP,"platforms":[p],"platformSettings":{n:S[n]}})
            if "postGroupId" not in r: print(n,"NOT DRAFTED:",json.dumps(r)[:400]); continue
            g=r["postGroupId"]; u=pub("POST","get-upload-url",{"fileName":NAME,"contentType":"video/mp4","type":"video","postGroupId":g})["uploadUrl"]
            h=subprocess.run(["curl","-sS","-m","150","-w","%{http_code}","-X","PUT",u,"-H","Content-Type: video/mp4","-H","Expect:","--data-binary",f"@{T}"],capture_output=True).stdout.decode()
            d=pub("GET","get-post/"+g); print(n,g,"upload",h[-3:],d["status"],d["platforms"],d["platformSettings"][n],"files",len(d["media"]))
            if h.endswith("200") and len(d["media"])==1: st.setdefault("drafts",{})[n]=g; save()
            else: print(n,"UPLOAD FAILED")
    elif cmd=="publish":
        sent=st.setdefault("sent",{})
        q="mutation($i:CreatePostInput!){createPost(input:$i){__typename ... on PostActionSuccess{post{id status}} ... on MutationError{message}}}"
        for n,(ch,_) in BUF.items():
            if n in sent: print(n,"already sent, skipped"); continue
            t,m=(CAP,{"instagram":{"type":"reel","shouldShareToFeed":True,"isAiGenerated":True}}) if n=="instagram" else (CAP+"\n\nMade with AI tools, including the narration.",{"facebook":{"type":"reel"}})
            sent[n]="trying"; save()   # an unclear answer stays "trying": look at the account before sending again
            r=buf(q,{"i":{"channelId":ch,"text":t,"assets":[{"video":{"id":st["asset"]}}],"metadata":m,"mode":"shareNow","schedulingType":"automatic","needsApproval":False,"aiAssisted":True}}); print(n,json.dumps(r)[:300])
            c=(r.get("data") or {}).get("createPost") or {}
            if c.get("post"): sent[n]=c["post"]["id"]
            elif c.get("message"): del sent[n]
            save()
        for n in PUB:
            if n in sent: print(n,"already sent, skipped"); continue
            g=st.get("drafts",{}).get(n)
            if not g: print(n,"HAS NO DRAFT, not posted"); continue
            t=(now()+datetime.timedelta(seconds=25)).strftime("%Y-%m-%dT%H:%M:%S.000Z"); r=pub("PUT","update-post/"+g,{"status":"scheduled","scheduledTime":t})
            print(n,r.get("message") or json.dumps(r)[:400])
            if "success" in (r.get("message") or "").lower(): sent[n]=g; save()
    elif cmd=="status":
        for n,i in st.get("sent",{}).items():
            if n in BUF: print(n,json.dumps(buf("query($i:PostInput!){post(input:$i){status externalLink error{message}}}",{"i":{"id":i}}).get("data")))
            else:
                for p in pub("GET","get-post/"+i)["posts"]: print(n,p["status"],p.get("permalink"),p.get("error") or p.get("errorMessage") or "")
main()
