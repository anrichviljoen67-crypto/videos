"""Narration. python voice.py [episode]  Writes epN/audio/narration.wav and epN/timing.json (start/end of every word)."""
import json, os, re, sys, difflib
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
import sherpa_onnx
ROOT = Path(__file__).parent
M = Path(os.environ["HUSH_MODELS"])
SR = 48000
EP = sys.argv[1] if len(sys.argv) > 1 else "1"
# id, text, gap after (s), voice, speed
LINES = [
 ("nine",   "Nine knights want me dead, because my sword is too big.", .10),
 ("steel",  "In this city, swords aren't made of steel.", .08),
 ("secret", "They're made of your worst secret.", .16),
 ("small",  "Small secret? Weak sword.", .10),
 ("cake",   "He ate his brother's birthday cake.", .16),
 ("dark",   "Dark secret? Unstoppable sword.", .12),
 ("mine",   "And mine is taller than the castle.", .16),
 ("forgot", "The problem is, I can't remember what I did.", 1.25),   # title
 ("woke",   "I woke up one hour ago, falling out of the sky.", .08),
 ("name",   "No name. No memories. Just this crown, and this sword.", .12),
 ("swings", "The captain swings first.", .22),
 ("bell",   "I swing back, and cut a bell tower in half.", .30),
 ("oops",   "Oops.", .28),
 ("fast",   "But he's faster than me. And my sword is way too heavy.", .10),
 ("oneway", "There's only one way to break a sword like his.", .10),
 ("aloud",  "You say the secret out loud.", .14),
 ("medal",  "So I look at his medal. The name on it isn't his.", .14),
 ("giant",  "You never killed the giant. You ran.", .50),
 ("dust",   "And his sword turns to dust.", .16),
 ("eight",  "Eight knights step back. They all have secrets too.", .30),
 ("bells",  "Then, every bell in the city stops.", .35),
 ("comes",  "Something white is walking over the rooftops.", .14),
 ("conf",   "The Confessor. She can hear a secret, like a heartbeat.", .10),
 ("nosword","She has no sword. She has never needed one.", .16),
 ("ear",    "She puts her ear to my blade, and for the first time, she looks scared.", .25),
 ("queen",  "Where is the queen?", .40, "af_nicole", 1.0),
 ("dunno",  "I don't know, I say.", .55),
 ("grows",  "And my sword grows.", .55),
 ("vote",   "So what am I hiding? A, I stole this crown. B, I am the queen.", .15),
 ("before", "Tell me, before she does.", .9),
]
if EP != "1": LINES = [tuple(l) for l in json.load(open(ROOT/f"ep{EP}/script.json"))]
def trim(a, sr, th=.012):
    i = np.where(np.abs(a) > th)[0]
    return a[max(0, i[0]-int(.02*sr)): i[-1]+int(.06*sr)]
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
k = Kokoro(str(M/"kokoro-v1.0.onnx"), str(M/"voices-v1.0.bin"))
d = str(M/"asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8")
asr = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+"/encoder.int8.onnx", decoder=d+"/decoder.int8.onnx",
      joiner=d+"/joiner.int8.onnx", tokens=d+"/tokens.txt", num_threads=4, model_type="nemo_transducer")
out, t, info = [np.zeros(int(.05*SR))], .05, []
for L in LINES:
    id, text, gap = L[:3]; voice = L[3] if len(L) > 3 else "af_heart"; speed = L[4] if len(L) > 4 else 1.12
    vn, _, up = voice.partition("+"); up = float(up or 1)      # "af_sky+1.17" = that voice, pitched up
    a, sr = k.create(text, voice=vn, speed=speed/up, lang="en-us")
    if up != 1: a = resample_poly(a, 100, round(100*up))
    a = trim(a, sr); a = a/np.sqrt(np.mean(a**2))*.1
    s = asr.create_stream(); s.accept_waveform(sr, np.concatenate([a, np.zeros(sr//4)]).astype(np.float32)); asr.decode_stream(s)
    heard = []
    for tok, ts in zip(s.result.tokens, s.result.timestamps):
        if tok.startswith((" ", "▁")) or not heard: heard.append([tok.strip(" ▁"), ts])
        else: heard[-1][0] += tok
    words = text.split(); dur = len(a)/sr
    sm = difflib.SequenceMatcher(None, [norm(w) for w in words], [norm(h[0]) for h in heard])
    st = [None]*len(words)
    for b in sm.get_matching_blocks():
        for j in range(b.size): st[b.a+j] = heard[b.b+j][1]
    st[0] = 0.0
    n = len(words); known = [i for i in range(n) if st[i] is not None]
    st = list(np.interp(range(n+1), known+[n], [st[i] for i in known]+[dur]))
    if len(L) > 5: st = L[5]+[dur]   # word starts set by hand
    flag = "" if [norm(w) for w in words] == [norm(h[0]) for h in heard] else "   <<<<< heard: "+s.result.text
    print(f"{t:6.2f} {dur:5.2f} {id:8s} {text}{flag}")
    info.append(dict(id=id, start=round(t,3), end=round(t+dur,3), voice=voice,
        words=[dict(w=w, s=round(t+st[i],3), e=round(t+st[i+1],3)) for i,w in enumerate(words)]))
    out += [resample_poly(a, SR, sr), np.zeros(int(gap*SR))]; t = sum(map(len,out))/SR
y = np.concatenate(out); sf.write(ROOT/f"ep{EP}/audio/narration.wav", y*.9/np.abs(y).max(), SR, subtype="PCM_24")
json.dump(dict(total=round(t,3), lines=info), open(ROOT/f"ep{EP}/timing.json","w"), indent=1)
print("total", t)
