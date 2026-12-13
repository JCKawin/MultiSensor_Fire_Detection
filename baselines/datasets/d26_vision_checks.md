# Other vision datasets (D2.6)

Opened 2026-12-14. One Pyronear validation shard was converted. One FIgLib sequence was stored and not labeled. The other sets were not downloaded.

## D2.6a Corsican Fire Database

A search fetch of https://feuxdeforet.universita.corsica/article.php?id_site=33&id_menu=0&id_rub=572&id_cat=0&id_art=2133&lang=en returned the article text. It says the database has 500 visual-range images, 100 visual and near-infrared pairs, and 5 sequences of pairs, and that http://cfdb.univ-corse.fr/ can be downloaded after a user account and password. A direct request from this machine to that article URL timed out after 40 seconds. A request to http://cfdb.univ-corse.fr/ failed before a response. No files were downloaded. See `MANUAL_STEPS.md`.

## D2.6b BoWFire

- Repository API: https://api.bitbucket.org/2.0/repositories/gbdi/bowfire-dataset. Public. Created 2017-04-07T10:50:33.510058+00:00. Updated 2017-04-07T11:27:42.287248+00:00. API `size` 62688. Owner display name GBDI.
- The master listing has one file, `README.md`, 65 bytes, commit `ee2899456492f4d98966002cb28e0f204dd1c587`. The README text is the downloads URL and nothing else. There is no LICENSE file in that listing.
- Downloads API lists `BoWFireDataset.zip`, 291,275,697 bytes, created 2019-03-26T15:07:28.490539+00:00, uploader display name Willian Dener de Oliveira.
- The zip transfer was stopped and the partial file was deleted. The repository does not state a license, so the set is `LICENSE_UNCLEAR` and was not converted. A Kaggle reupload was not used.

## D2.6c MIVIA

https://mivia.unisa.it/datasets/video-analysis-datasets/fire-detection-dataset/ and the smoke-detection URL both returned HTTP 200 with a 1,711-byte HTML shell. The body is a JavaScript app root and does not contain a video table or a file URL. No video was downloaded. A search extract of the fire URL showed an older article (31 videos). That text is not in the HTML fetched here, so it is not used as the current page.

## D2.6d FIgLib / HPWREN

- Page: https://www.hpwren.ucsd.edu/FIgLib. Last update on the page: November 1, 2026. It says the archive has more than 500 sequences and, as of November 2026, is more than 100 GB. The index https://cdn.hpwren.ucsd.edu/HPWREN-FIgLib-Data/index.html says "Tar directory of 528 image sequences" and lists 528 sequence links.
- License page https://www.hpwren.ucsd.edu/cc.html was opened. Archived HPWREN data, including FIgLib, is CC BY-NC 4.0, copyright The Regents of the University of California. The page says non-commercial purposes include research and training or evaluating machine-learning models. Minimum credit: "Data courtesy of HPWREN, University of California San Diego (https://www.hpwren.ucsd.edu)." The page also asks for the Dewangan et al. 2022 citation when FIgLib is used. That paper was not opened. The CC BY-NC legal-code page was not fetched.
- File names on the page encode `offset_(sec)_from_visible_plume_appearance`. That offset was stored. It was not mapped to a smoke class. The page does not say every negative offset is smoke-free.
- Downloaded sequence: `20160604_FIRE_rm-n-mobo-c`, 81 JPEGs, 58,129,758 bytes. The index page says "MP4 summary for 81 images". The MP4 was not downloaded. The first JPEG HEAD `Content-Length` was 715,720, which matches the file. Forty names have a negative offset, one is 0, and forty are positive. Positive offsets are stored with the HTML `%2B` encoding in the file name. The index is `datasets/figlib/sequence_20160604_FIRE_rm-n-mobo-c.csv`. No COCO file was written.

## D2.6e Pyronear

- Dataset card and API: https://huggingface.co/datasets/pyronear/pyro-sdis. API id `pyronear/pyro-sdis`, sha `ebfc02d0cba7f7dfe0623d13bcf0f0aa8a38e3ee`, `lastModified` 2026-09-23T11:24:00.000Z, `createdAt` 2024-12-20T08:13:06.000Z, `gated` false. Card license `apache-2.0`. The Apache legal text was not fetched. `data.yaml` says `nc: 1` and `names: ['smoke']`.
- Card counts for the current `main` release, called v2.0 (2026) on the card: 12,378 images, train 11,249, val 1,129, 10,744 images with smoke, 12,137 smoke instances, 1,634 images without smoke. v1.0 (2024) is listed as 33,636 images and was not downloaded. The card says v2.0 keeps at most 10 images per smoke sequence and that smoke boxes use class `0`.
- Downloaded file: `data/val-00000-of-00001.parquet`, 121,991,632 bytes, SHA256 `740ccbe5343d7019d417cb9020d9ac82d07902c0efcea3cb8f933760a4f1008a`. Train shards were not downloaded. The official val split was kept. It was not reshuffled into 70/15/15.
- The shard has 1,129 rows. Every image is 1280×720 JPEG. Annotations are YOLO class 0 only. 148 images have an empty annotation string. The other 981 images produce 1,099 boxes. COCO category id is 2 (`smoke`). Category id 1 (`fire`) has no boxes. Partners in this shard: biobio, engie, force-06, ohiggins, sdis-07, sdis-12, sdis-77, sis-67. Twenty preview images with boxes are under `datasets/raw/pyro_sdis/_preview/`. `harness/tests/test_loader_pyro_sdis.py` reads `datasets/processed/pyro_sdis/val.json` and skips when that file is absent.
- https://github.com/pyronear/pyro-dataset README was opened. Pulling the data requires a DVC remote that the README says is granted by the team. That remote was not requested and no DVC pull was run.
- The arXiv abstract for 2402.05349 appeared in a search result. The data URL in that extract was not a real link, and the abstract page was not opened. PYRONEAR-2025 is not a downloaded set.

## D2.6f Roboflow

`curl` of https://universe.roboflow.com/search?q=fire+smoke returned HTTP 403. A search extract of a Universe results page listed image counts without a dataset name beside most of the larger counts, so a top-5-by-size list was not made. One named page in that extract, https://universe.roboflow.com/tata-meta-19tsj/fire-smoke-94vnx, says 37k images and CC BY 4.0. No Roboflow export was downloaded. Export needs an account. See `MANUAL_STEPS.md`. Whether any of these repackage D-Fire is still unchecked (D2.9).

## D2.6g Kaggle

These dataset URLs returned HTTP 200 HTML shells. The shell meta descriptions below are on the page. License names and byte sizes that appeared only in a search extract are not in these shells, so they are not recorded.

| URL | Name in the shell | Meta description on the page |
|---|---|---|
| https://www.kaggle.com/datasets/meddj23244/fisheye-indoor-fire-detection-dataset | Fisheye Indoor Fire Detection Dataset | 61,648 indoor fisheye frames for fire/smoke detection, partially annotated |
| https://www.kaggle.com/datasets/mehmoodulhaq570/fire-dataset | Fire-dataset-for-yolo11 | approximately 30000 images |
| https://www.kaggle.com/datasets/muhammetzahitaydn/firesmokedetection | Fire-Smoke Detection Dataset | the shell description is the generic Kaggle marketing line, not a dataset count |
| https://www.kaggle.com/datasets/horton1314/ustssmoker | usts-smoker | the shell description is the generic Kaggle marketing line |
| https://www.kaggle.com/datasets/roscoekerby/firesmoke-detection-yolo-v9 | Fire/Smoke Detection YOLO v9 | "Where there is smoke, there is fire." |

No Kaggle file was downloaded. A download needs a Kaggle API token. A size ranking was not made from the shells. See `MANUAL_STEPS.md`. D-Fire overlap is still unchecked.
