# D2.8 Multimodal image + sensor search

Date: 2026-12-14. Twelve queries. Nothing was downloaded.

No file already on disk pairs a camera with an MQ-2 and an MLX90614 on one clock. The converted sets are image-only (Pyronear val, one FIgLib sequence, FCDNet) or sensor-only (NIST TN 1947, SB112, the Blattmann 100-row peek).

A search-tool extract is not a fetched page. Counts and byte sizes below are marked when the page body was fetched.

## Plain result

Two archives pair an image stream with a sensor stream, and a third pairs UAV video with an environmental CSV. None is the project's MQ-2 + MLX90614 + camera session, and none was saved.

- MmodalFire is indoor video plus six physical channels (smoke density, temperature, three infrared wavelengths, ultraviolet). The Scientific Data article was fetched. The Figshare zip was not, because the host returned an AWS WAF challenge. The article license is CC BY 4.0. The zip's own license line was not read.
- MultimodalGas is a thermal camera plus MQ2, MQ3, MQ5, MQ6, MQ7, MQ8, and MQ135. The Mendeley page was fetched and states CC BY 4.0. The classes on that page are No Gas, Perfume, Smoke, and Mixture. It is not a room-fire development session. The byte size is not in the fetched HTML.
- FireSentry is outdoor UAV visible and infrared video plus one environmental CSV in the public Region A tree. The GitHub license field is null. It was not cloned.

FightwithFire, in a ScienceDirect table extract, is image plus audio and the table marks access N/A. No download URL was in that extract.

## Pages fetched this session

Nature article HTML, 411,779 bytes, final HTTP 200 after the cookie redirect: https://www.nature.com/articles/s41597-026-06810-6

Crossref work: https://api.crossref.org/works/10.1038/s41597-026-06810-6

Mendeley dataset page (web_fetch and open_page): https://data.mendeley.com/datasets/zkwgkjkjn9/2

FireSentry README raw, arXiv abs, GitHub repo API, and the Region A git tree: https://github.com/Munan222/FireSentry-Benchmark-Dataset commit f8693204071a871562a3b4b4e24797a6a0d3ae3f (2025-12-21T13:55:15Z). https://arxiv.org/abs/2512.03369

Figshare was not fetched. `curl.exe -sI -L --max-time 25` on https://springernature.figshare.com/articles/dataset/MmodalFire_A_Multimodal_Dataset_Comprising_Video_and_Physical_Sensing_Data_for_Detecting_Indoor_Fires/28804448 returned HTTP/1.1 202 Accepted, Server awselb/2.0, Date Sun, 13 Dec 2026 20:49:29 GMT, Content-Length 0, `x-amzn-waf-action: challenge`. doi.org/10.6084/m9.figshare.28804448 redirects to that same URL. The Mendeley API `https://api.mendeley.com/datasets/zkwgkjkjn9` returned HTTP 401.

## MmodalFire, from the fetched article

Authors on the page: Yang Jia, Yihan Guo, Yetang Chen, Xinmeng Zhang, Gang Wang, Qixing Zhang. Cite: Sci Data 13, 489 (2026). https://doi.org/10.1038/s41597-026-06810-6

The rights block says the article is licensed under a Creative Commons Attribution 4.0 International License and links http://creativecommons.org/licenses/by/4.0/. Crossref lists the same URL for the article. The legal-code page was not fetched. The Figshare item's license heading was not read.

The abstract says 65 videos simultaneously captured six physical sensing data types: smoke density, temperature, and infrared and ultraviolet radiation at 5 μm, 4.4 μm, and 3.8 μm. Sequences are labeled fire or non-fire. Materials named in the body: wood, cotton rope, polyurethane foam, n-heptane. Negative samples named in the usage notes: dry ice and water mist.

Data Records says the files are on Figshare (reference 40, DOI 10.6084/m9.figshare.28804448) in two folders, MmodalFire (Xi'an) and MmodalFire (Hefei). Each has InertialData, VideoData, and a worksheet. Example CSV name in the article: sub1_trx.csv. The article says the six channels are dimensionless sensor outputs.

The methods text says each video was approximately 45 s, video is 12 fps, and the temperature and smoke channels are written 64 times per second with a 4 s update interval (identical values inside those 4 s). The figure 5 caption says 65 videos lasting more than 45 s. The usage notes say the dataset contains more than 700 minutes of video. Those three sentences are all in the fetched HTML. They were not reconciled. The zip was not opened, so neither duration was checked on the files.

The same section says the channels were aligned by searching for the best local alignment of a 5 s segment, because the sampling rates differ. The article claims simultaneous capture and also describes a later alignment step. File timestamps were not inspected.

Code link in the article: https://github.com/SiliconSisyphus/MultiModal-fire-detection. That repository was not opened.

A search extract of the Figshare item shows the string "Download ( 4.59 GB )" and the posted time 2026-03-28 07:03. That string is not from a fetched page body. The zip was not started. A human has to open the item in a browser (MANUAL_STEPS.md, D2.8).

These channels are not MQ-2, not DHT22, and not MLX90614. If the CSVs and videos are later used together, the pairing is the paper's capture design, not a join on the class label alone. Do not title that work PROXY, NOT EVIDENCE unless the files show that the clocks were never shared. Do not claim a verified shared clock until the CSVs are read.

## MultimodalGas, from the fetched Mendeley page

https://data.mendeley.com/datasets/zkwgkjkjn9/2

Published 10 June 2022, version 2, DOI 10.17632/zkwgkjkjn9.2. Contributors: Parag Narkhede, Rahee Walambe, Pulkit Chandel, Shruti Mandaokar, Ketan Kotecha. The page says simultaneous measurements from MQ2, MQ3, MQ5, MQ6, MQ7, MQ8, MQ135 and a thermal imaging camera. Classes: No Gas, Perfume, Smoke, Mixture of Perfume and Smoke. Licence on the page: CC BY 4.0. The fetched HTML shows "Download All" and an empty Files section. It does not print a byte size or a sample count.

A search result for https://doi.org/10.17632/zkwgkjkjn9 includes the lines "Download All 2.64 GB", "Gas Sensors Measurements", and "Thermal Camera Images". That DOI URL was not fetched with web_fetch. A Mendeley catalogue search extract says 6400 samples, 1600 per class, and Dataset License CC BY 4.0. That catalogue page was not fetched. A Kaggle reupload extract says CC BY-NC-SA 4.0 and 2,667,045,542 bytes. That copy was not used.

Not downloaded. It is not an indoor fire-development session.

## FireSentry, from the fetched README, abs page, and git tree

arXiv:2512.03369, submitted 2025-12-03. Authors on the abs page: Nan Zhou, Huandong Wang, Jiahao Li, Han Li, Yali Song, Qiuhua Wang, Yong Li, Xinlei Chen. The abs page shows a CC BY 4.0 icon for the article. The abstract says synchronized UAV visible and infrared video, in-situ environmental measurements, and manually validated fire masks. The README names PM2.5, PM10, CO, SO2, NO2, O3, VOC, temperature, humidity, wind speed, and wind direction.

GitHub API `license` is null. Repo `size` field is 323562 (GitHub's kilobyte field). The repo was not cloned.

The README says Region A is public and Regions B–E are available after publication, and that forestry data is restricted at gscloud.cn. The contents API for commit f869320 lists directories Region A, Region B, Region C, Region D, and Region E. Only Region A was listed. It contains:

- Environmental Info/P171-1020.csv, 199,876 bytes
- Fire Mask Videos/video_001.mp4 through video_070.mp4
- Infrared Videos/video_001.mp4 through video_070.mp4
- Visible Light/00000.jpg through 00070.jpg (71 files)

The CSV was not downloaded, so its columns were not checked. This is not an indoor room and it does not name MQ-2 or MLX90614. Resolution and frame-count claims from other sites were not copied.

## Queries

1. `synchronized camera and gas sensor fire dataset`  
   Hugging Face jna-358/fire_actioncam: three synchronized GoPro cameras, no gas sensor. Kaggle vehicle-gas card extract: MQ2, LM35, IR flame, 4,000 rows, no camera in the extract. ScienceDirect S266682702500146X table extract: FightwithFire image+audio, MultimodalGas image+gas. Zenodo 6616632 is SB112, already converted, sensors only. Pages other than SB112 (already opened in D2.5) were not fetched for this query.

2. `multimodal fire dataset sensor video`  
   Nature article and PDF extracts for MmodalFire (the HTML was fetched separately). Zenodo 17047113 MultiFire20K: UAV images, not a gas sensor. PubMed abstract of the same MmodalFire paper.

3. `indoor fire experiment video temperature smoke dataset`  
   Zenodo 15826133 Indoor Fire Smoke: 5,000 images, zip labeled 200.5 MB, no sensor series in the extract. MmodalFire PDF and Table 2 extracts. Mendeley m85f9h6g9j: 2,900 rows, 18 columns, chamber sensors, no video in the description. Mendeley npk2zcm85h: 305,304 rows, EN 54 room sensors including CO2, no video in the description. Those Mendeley pages were not fetched with web_fetch. Neither zip was downloaded.

4. `paired video and MQ-2 fire dataset download`  
   FLAME 2 DataPort (already opened in D2.7): RGB+IR video, no MQ-2. GitHub steffensbola/furg-fire-dataset: video plus boxes, no gas sensor. MmodalFire PDF. USDA in-fire videos. Hugging Face zwanderer/smolvlm2-fire-videos: a `sensors` dict of wind, humidity, and temperature sits in the prompt text of the card extract. The card was not fetched, so that dict was not treated as a logged instrument.

5. `thermal camera and smoke sensor synchronized fire dataset`  
   Zenodo 15173055 SmokeBasement: thermal plus lidar, drill smoke, not a gas sensor. Mendeley x6gty88k4f FLAME-T: thermal images only. MmodalFire PDF. MDPI 2072-4292/17/15/2593 RGBT-3M: RGB+thermal forest video, not a gas sensor. None of these pages were fetched beyond the search extract. None were downloaded.

6. `multisensor fire dataset video temperature CO2`  
   MmodalFire PDF and usage notes. Mendeley npk2zcm85h again (sensor-only extract). Sheffield figshare 10.15131/shef.data.25444819: thermal and RGB video, search extract says "Download all ( 20.93 GB )". Not a gas sensor. Not downloaded. The same query's search extract of the Figshare MmodalFire item contains "Download ( 4.59 GB )". Direct fetch of that host returned the WAF challenge above, so 4.59 GB stays unread from a page body.

7. `MmodalFire figshare license download`  
   selectdataset.com points at figshare.com/articles/.../28804448. PMC copy of the usage notes and the code URL. Nature PDF Data Records. Figure 5 caption. No license heading was in these extracts. The article license was read from the fetched Nature HTML, not from Figshare.

8. `MultimodalGas Narkhede thermal gas sensor dataset mendeley`  
   DOI search extract includes "Download All 2.64 GB" and the two folder names. The dataset URL was fetched separately and does not include that size. Catalogue and ResearchGate extracts say 6400 samples and CC BY 4.0. Kaggle aryashah2k extract says CC BY-NC-SA 4.0. The Kaggle page was not used.

9. `synchronized image and MQ2 temperature fire dataset`  
   The vehicle-gas Kaggle extract again (no camera). MultimodalGas DOI extract again. A Dundee PDF extract names MQ-2 and MQ-7 and points at https://github.com/SiYC/Fire-experimental-dataset. That repository was not opened. No image-plus-MQ-2 archive was fetched.

10. `indoor room fire video aligned with CO2 temperature dataset`  
    MmodalFire PDF (alignment paragraph). Kaggle saurabhshahane indoor laboratory fire: humidity, temperature, MQ139, TVOC, eCO2, license line CC BY-NC 4.0, size 111,053 bytes, no video in the card extract. MDPI 10.3390/fire5010011 extract: DHT22 and SGP30, Mendeley f3mjnbm9b3, no video. EN 54 room Mendeley extract again, sensor-only. No video-plus-CO2 file was fetched.

11. `FightwithFire image audio fire dataset download`  
    ScienceDirect S266682702500146X table extract: FightwithFire 2023, Image+Audio, JPG+Wav, 2,864 audio and 5,060 images, Fire/No Fire, access N/A. The same extract links MultimodalGas to the Mendeley URL. GitHub SayedPedramHaeri/Toward-AI-Driven-Fire-Imagery indexes MultimodalGas and does not add a FightwithFire file URL in the extract. D-Fire and an image-only Mendeley set (7jk6xh7h6w, 1.71 GB) also appeared. The ScienceDirect page was not fetched. No FightwithFire download exists in these results. Image plus audio is not camera plus gas.

12. `FireSentry wildfire UAV environmental sensor dataset download`  
    arXiv HTML and abs (the abs page was also fetched). GitHub README (also fetched). Zenodo 13732947 FireMan-UAV-RGBT: RGB and thermal video, zips labeled 6.4 GB and 33.0 GB, no gas sensor in the extract. Not downloaded.

## What was not found

No query returned a downloadable archive of a camera, an MQ-2, and an MLX90614 on one clock. Query 9's closest MQ-2 hits are a sensor-only vehicle card (search extract) and MultimodalGas (thermal camera plus an MQ array, perfume and smoke classes).
