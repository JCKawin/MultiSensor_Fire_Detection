# D2.7 thermal / IR checks

Retrieval date 2026-12-14. Pages below were opened unless a line says the page was not opened.

## FLAME 1

Opened https://ieee-dataport.org/open-access/flame-dataset-aerial-imagery-pile-burn-detection-using-drones-uavs

License line links Creative Commons Attribution to https://creativecommons.org/licenses/by/4.0/. DOI 10.21227/qad6-r683. Created Thu, 11/19/2020 - 20:03. Last updated Fri, 09/25/2026 - 17:31. Citation authors on the page: Alireza Shamsoshoara, Fatemeh Afghah, Abolfazl Razi, Liming Zheng, Peter Fulé, Erik Blasch.

The instructions text says 39,375 frames labeled Fire vs Non-Fire for training, 8,617 frames for test, and 2,003 frames with 2,003 masks for segmentation. File sizes in that same instructions text: Zenmuse videos 1.2 GB and 503 MB at 1280x720; WhiteHot thermal 45 MB; GreenHot 153 MB; fusion heatmap 2.83 GB; Phantom test video 32 GB at 3840x2160; training frames 1.3 GB; test frames 301 MB; segmentation frames 5.3 GB; masks 23.4 MB. The file list on the same page names "1) Raw video from Zenmuse X4S cameras (Size: 1.14 GB)", "2) ... (Size: 479.79 MB)", "3) Raw video from FLIR Vue pro R (Size: 43.35 MB)", "4-GreenHot.mov (Size: 146.49 MB)", "5-Thermal_Fusion.mov (Size: 2.83 GB)", and "4) Raw video from FLIR Vue pro R (Size: 32.56 GB)". The list was cut off in the fetch after that line, so later file-list rows were not read. The page says open-access files are accessible to logged-in users and that a free IEEE account is enough. Nothing was downloaded.

## FLAME 2

Opened https://ieee-dataport.org/open-access/flame-2-fire-detection-and-modeling-aerial-multi-spectral-image-dataset

License line links the same CC BY 4.0 deed. DOI 10.21227/swyw-6j78. Created Tue, 08/30/2022 - 01:30. Last updated Fri, 10/09/2026 - 11:18. The page cites IEEE Access DOI 10.1109/ACCESS.2022.3222805. That article page was not opened. The instructions text says 53,541 RGB/IR frame pairs, with Fire/NoFire and Smoke/NoSmoke labels. File-list sizes read from the page include [#1) Video Pair 1.zip (3.81 GB)], [#1-7) All Video Pairs.zip (13.61 GB)], [#8) Original Resolution Frame Pairs.zip (126.45 GB)], [#9) 254p Frame Pairs.zip (8.3 GB)], and [#10) Frame Pair Labels.txt (543 bytes)]. The same login sentence is on the page. Nothing was downloaded.

A search result named FLAME2-DT at https://ieee-dataport.org/documents/flame2-dt. That page was not opened. It is not FLAME 2, and no Baidu link was used.

## FLAME 3

Opened https://ieee-dataport.org/open-access/flame-3-radiometric-thermal-uav-imagery-wildfire-management and https://sites.google.com/g.clemson.edu/is-win-lab/resources/datasets

License line links the same CC BY 4.0 deed. DOI 10.21227/w0mz-aq48. Created Sun, 12/22/2024 - 20:24. Last updated Sun, 12/22/2024 - 20:33. The abstract says 622 image quartets labeled Fire and 116 labeled No Fire. Each quartet is raw RGB, raw thermal, corrected-FOV RGB, and a thermal TIFF. Raw RGB is listed as 4000 x 3000 JPG. Thermal TIFF is 640 x 512. The file list names CVSubset_zip and NADIRPlots_zip and does not print a byte size. The same login sentence is on the page. The Clemson page also links two Kaggle datasets and https://www.arxiv.org/abs/2412.02831. Those Kaggle pages and the arXiv abstract page were not opened. Nothing was downloaded.

## FCDNet thermal wildfire cores

Opened https://ieee-dataport.org/documents/thermal-images-wildfire-core-detection and https://github.com/WangLF1996/FCDNet-Dataset-and-Algorithm and the raw DATASET_LICENSE and datasets/README.txt.

DataPort license line links CC BY 4.0. DOI 10.21227/k0kc-rv13. Created and updated Wed, 11/27/2024 - 02:14. File list: Fire_dataset_thermal_imaging.zip (Size: 50.42 MB). That zip was not downloaded. The GitHub tree was downloaded instead.

Commit c71f66db768c3ae1f0aaaaec38c2dc85717be36c (2025-04-21T08:48:47Z). main.zip 54,806,793 bytes, SHA256 a8473a78c1f547dcd57558daee3acd21e5ab6e23d8d43ba05fa203d438454b6c. DATASET_LICENSE states CC BY 4.0 and links the deed. The legal-code page was not fetched. The GitHub API reports the code license as MIT.

datasets/README.txt says the set has 3078 images, that Fire is annotated in YOLOv8 format, that images were resized to 640x640, and that augmentation created 3 versions of each source image. On disk: train 2676, valid 306, test 96, all `.jpg`, all 640x640 RGB. Label lines are five fields. Class id is only `0`. Boxes: train 2861, valid 320, test 105 (3286). Empty label files: train 202, valid 39, test 15 (256). There is no `data.yaml`. The bundled `annotations/instances_images.json` has 306 images, 320 boxes, and category id 0 named `fire`. Those boxes match the converted valid split within 2e-5 on every coordinate. The official directories were kept. YOLO class 0 was mapped to COCO fire=1. Category smoke=2 is present and unused.

Three of the 20 preview JPEGs were opened. The frames are false-color FLIR JPEGs. The green boxes sit on bright cores. A FLIR mark is in the frame and is not boxed. They are not radiometric TIFFs and they are not an AMG8833 or MLX90640 array. COCO JSON is in `datasets/processed/fcdnet/` and is gitignored. Previews are in `D:\fire-research-data\fcdnet\_preview\`.

## Thermopile arrays

Queries that were run:

- `AMG8833 fire dataset thermopile array`
- `"AMG8833" fire dataset github OR zenodo OR kaggle`
- `MLX90640 fire dataset thermopile array`
- `"MLX90640" fire dataset github OR zenodo OR kaggle download`
- Zenodo API `https://zenodo.org/api/records?q=AMG8833%20fire&size=3` (total 20593; the word fire matches broadly). First hit is a journal PDF, DOI 10.5281/zenodo.7062812, about an AMG8833 node. The file is a PDF, not an array archive. The next two hits are a software zip and an unrelated certificate. Later pages were not opened.
- Zenodo API `https://zenodo.org/api/records?q=MLX90640%20fire&size=3` (total 20598). The first three titles do not name MLX90640. Later pages were not opened.
- Opened https://raw.githubusercontent.com/InfoLab-SKKU/Thermal-Human-Detection/master/README.md. It says the images were collected with an MLX90640 at 32x24 for human detection. Not a fire set. Not downloaded.

No public fire-labeled AMG8833 or MLX90640 array archive was in those opened results. A Kaggle page titled "MLX90640 Thermal Image Dataset – Human & Non-Human" appeared in a search extract and was not opened, so its counts and license stay UNVERIFIED.

## MLX90614

Queries that were run:

- `MLX90614 dataset`. The opened-style search results were Melexis datasheet PDFs and driver repositories, not a reading archive.
- `MLX90614 temperature readings dataset fire OR download site:zenodo.org OR site:github.com OR site:kaggle.com`. Top results were driver repositories. A Kaggle title about a vehicle gas and fire set was in the extract and that page was not opened.
- Zenodo API `https://zenodo.org/api/records?q=MLX90614&size=5` (total 43). The first page is mostly papers. One dataset on that page is "Hyperlocal Urban Heat Data with a Mobile Platform", DOI 10.5281/zenodo.14531322, file SHI_dataset_2021.csv, 11,804,580 bytes. The description says ambient temperature is a Bosch BME280 and mean surface temperature is a Melexis MLX90614. It is sidewalk heat, not a fire session. It was not downloaded.

No fire-labeled MLX90614 reading archive was in those queries.
