# HUSHBLADE autopilot
Set by the user on 31 December 2026. Times are South Africa (Africa/Johannesburg).

| Time | What |
|---|---|
| 9:10 | start making the next episode |
| 10:10 | post it |
| 13:10 | start making the next episode |
| 14:10 | post it |

The user gave standing approval to post these episodes without asking each time, and to let Claude choose option A or B for each vote. It covers HUSHBLADE episodes on the four HUSHBLADE accounts only. If the user says stop, pause or change, that wins at once.

## Making an episode
1. `git pull`. If the voice tools are missing: `bash tools/setup.sh`, and use the `HUSH_MODELS` and python it prints.
2. The next number is one above the newest `epN` that has been sent (see `epN/post.json`). If an episode is finished but not sent, do not start another: that one goes out next.
3. Choose A or B: the one that makes the better story, not always the same letter. **Never say "you voted" or claim viewers chose, unless the user gave a real result.** Say it as Hush's own choice ("I pick B"). Write the choice and the reason in `SERIES.md`.
4. Read `SERIES.md` and the last two `shotsN.mjs`. Write the script, then voice (`voice.py N`), shots (`src/shotsN.mjs`), sound (`epN/score.py`, `sound.py N`).
5. Rules for every film: starts mid-action; never two shots of the same size back to back; the picture changes mid-sentence, at least every two seconds; strong hook in the first 5 seconds; about 60 seconds; rose red means a secret and nothing else; new jokes and places, not a copy of an earlier episode; ends on a new A or B.
6. Write "## Episode N post" in `ACCOUNTS.md` (YouTube title with "Ep N", caption).
7. `bash tools/render.sh N`.

## Checks, all needed before posting
- `EP=N node src/rules.mjs` says 0 rule breaks.
- Voice check: every line was understood, no clipped or misheard words.
- Scan: no blank, frozen or flash frames. Frame count is right. Loudness close to -14 LUFS, peak below -1 dBFS.
- Every shot has been looked at, in preview sheets and in the finished film. Faces not hidden, words not cut off, action beats really visible.
- Title and caption match the story. Nobody real is named or copied.

**If a check fails, fix it and post late. Never post a film that failed a check to be on time.** If it can't be fixed that day, skip the slot and tell the user.

## Posting
`python3 tools/post.py draft N`, read what it prints, then `python3 tools/post.py publish N`, then `status N` until all are sent.
- Only these accounts: YouTube HUSHBLADE, Instagram hushblade1, Facebook Hushblade, TikTok hushblade1. Never the other shows' accounts, and never through the Buffer connector or Zernio.
- `epN/post.json` stops double posting. If one says "trying", look at what really happened before sending again.
- AI label on for YouTube, Instagram and TikTok; the AI line is in the Facebook caption.
- Add the links to `ACCOUNTS.md`, commit, push, and send the user the phone copy with the links and which option was chosen.

## Limits
Publora's free plan allows 15 posts a month and each episode uses 2 (YouTube, TikTok). Two episodes a day needs about 120 a month. When it refuses: still post Instagram and Facebook, keep the film for the other two, and tell the user once in plain words. Never buy or upgrade anything, and don't open extra accounts to get round the limit.
