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

## D2.1 — D-Fire
- Why blocked: login
- URL: https://1drv.ms/u/c/c0bd25b6b048b01d/EbLgD7bES4FDvUN37Grxn8QBF5gIBBc7YV2qklF08GCiBw
- Human does: 1. Open that OneDrive link in a browser (the anonymous API returned HTTP 401 and a direct HEAD returned HTTP 403). 2. Download the "images and labels" archive. 3. If the share offers the pre-split train/validation/test folder, download that too: https://1drv.ms/f/c/c0bd25b6b048b01d/Ema8FFze8mFIlM1Hn81BUUgBE3vnnmK4SQxybS-nHRt2pA?e=6rk0aN 4. Do not use a Kaggle reupload. 5. Save the files under `D:\fire-research-data\dfire\` (E: is under the 15% free-space floor).
- Put result at: `D:\fire-research-data\dfire\`
- Then agent resumes with: row D2.1, junction that folder to `baselines/datasets/raw/dfire`, write SHA256 into SOURCE.txt, peek 100 images, convert a 2,000-image subset to COCO.

