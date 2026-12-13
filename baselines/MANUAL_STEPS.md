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

## D2.6a — Corsican Fire Database
- Why blocked: login
- URL: http://cfdb.univ-corse.fr/
- Human does: 1. A direct request to the university article and to this host timed out from this machine. 2. Request a research account at the Corsican Fire Database. 3. Download the visual-range stills first, not the whole multimodal archive. 4. Save them under `D:\fire-research-data\corsican\`.
- Put result at: `D:\fire-research-data\corsican\`
- Then agent resumes with: row D2.6a, junction to `baselines/datasets/raw/corsican`, record the license that comes with the account, and convert a 2,000-image subset only if that license is clear.

## D2.6f — Roboflow Universe fire/smoke
- Why blocked: login
- URL: https://universe.roboflow.com/search?q=fire+smoke
- Human does: 1. `curl` of that search URL returned HTTP 403. 2. Sign in to Roboflow. 3. Sort public fire/smoke datasets by image count and write down the top five names, URLs, image counts, and licenses. 4. Do not download a full export until that list is in `datasets/d26_vision_checks.md`.
- Put result at: `baselines/datasets/d26_vision_checks.md`
- Then agent resumes with: row D2.6f. A download still has to stay under the disk floor and is a subset first.

## D2.6g — Kaggle fire/smoke
- Why blocked: token
- URL: https://www.kaggle.com/datasets
- Human does: 1. Create a Kaggle API token. 2. Do not paste the token into the chat or into this file. 3. Put `kaggle.json` in the user Kaggle config folder. 4. Tell the agent the token file is in place.
- Put result at: the Kaggle config folder, outside the repo
- Then agent resumes with: row D2.6g, using the token only to list dataset sizes and to download one subset under 2 GB onto `D:\fire-research-data\`.

