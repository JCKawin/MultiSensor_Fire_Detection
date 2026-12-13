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

## D2.7a — FLAME 1, FLAME 2, FLAME 3
- Why blocked: login
- URL: https://ieee-dataport.org/open-access/flame-2-fire-detection-and-modeling-aerial-multi-spectral-image-dataset
- Human does: 1. Create a free IEEE account. The opened pages say open-access files need a login and that IEEE membership is not required. 2. Do not download FLAME 2 item #8 (126.45 GB), item #9 (8.3 GB), or the 13.61 GB all-pairs zip. 3. For a first subset, download FLAME 1 file "3) Raw video from FLIR Vue pro R" (the file list says 43.35 MB) only. 4. On the FLAME 3 page, read the size printed on CVSubset_zip. Download it only if that size is under 2 GB, and write the size down. 5. Save files under `D:\fire-research-data\flame\`. 6. Do not use a Baidu link. FLAME2-DT is a different set.
- Put result at: `D:\fire-research-data\flame\`
- Then agent resumes with: row D2.7a, junction to `baselines/datasets/raw/flame`, record SHA256, and convert at most a 2,000-frame subset. The Kaggle FLAME 3 mirrors still need the token from D2.6g.

## D2.8 — MmodalFire Figshare zip
- Why blocked: the file host returns an AWS WAF challenge to curl. The article page was fetched. The zip was not.
- URL: https://springernature.figshare.com/articles/dataset/MmodalFire_A_Multimodal_Dataset_Comprising_Video_and_Physical_Sensing_Data_for_Detecting_Indoor_Fires/28804448
- Human does: 1. Open that URL in a browser. 2. Write down the size printed on the download button and the license heading. 3. If the printed size is under 8 GB, save the zip under `D:\fire-research-data\mmodalfire\`. 4. Do not paste a cookie or a token into the chat.
- Put result at: `D:\fire-research-data\mmodalfire\`
- Then agent resumes with: record SHA256, junction to `baselines/datasets/raw/mmodalfire`, and convert one laboratory folder only. The sensors are not MQ-2 or MLX90614.

## S3.A1a — Chen 2004 color rules
- Why blocked: the PDF is behind IEEE sign-in or purchase. The abstract was seen. The rule equations were not.
- URL: https://ieeexplore.ieee.org/document/1421401
- Human does: 1. Sign in to IEEE Xplore. 2. Save the PDF for DOI 10.1109/ICIP.2004.1421401 under `D:\fire-research-data\papers\chen2004-icip.pdf`. 3. Do not paste an IEEE cookie or password into the chat.
- Put result at: `D:\fire-research-data\papers\chen2004-icip.pdf`
- Then agent resumes with: copy each RGB/HSI rule and the frame-difference cue exactly as printed, with the page citation, into `systems/S3.A1a_vision_color_rule/`. Do not substitute thresholds from a later paper.

