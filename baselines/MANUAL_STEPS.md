# MANUAL STEPS (human actions the agent could not do)

Agent: append one block per item using EXACTLY this format. Never put secrets here.

```
## <ID> — <dataset/system name>
- Why blocked: <login | token | license acceptance | form | paywall | other>
- URL: <exact URL>
- Human does: <numbered exact steps>
- Put result at: <exact path under ~/fire-research/baselines/>
- Then agent resumes with: <exact command or STATUS row to flip to TODO>
```

(no entries yet)

## E0.1 — ffmpeg and aria2c
- Why blocked: other
- URL: https://www.gyan.dev/ffmpeg/builds/ and https://github.com/aria2/aria2/releases
- Human does: 1. Install ffmpeg and add it to PATH (winget id `Gyan.FFmpeg`, or a static build). 2. Install aria2c and add it to PATH (winget id `aria2.aria2`). 3. Open a new shell and confirm `ffmpeg -version` and `aria2c --version` both print a version line.
- Put result at: `baselines/env_report.md` (replace the NOT INSTALLED cells) 
- Then agent resumes with: row E0.1 note update only. Dataset work can continue with curl in the meantime. The harness does not need either tool.

