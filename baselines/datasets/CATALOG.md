# DATASET CATALOG

Agent: update each row IN PLACE; add rows at the bottom. All names below are LEADS from memory (status UNVERIFIED until you open the page). Delete nothing; mark `NOT_FOUND`.

Columns: `ID | Name | Modality | URL (opened) | License | Version/hash | #samples | Size | Download status | Relevance 1-5 | Best use | Known problems | Citation key`

| ID | Name | Modality | URL | License | Version/hash | #samples | Size | Download status | Relevance | Best use | Known problems | Cite key |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D2.1 | D-Fire | RGB image+boxes (fire, smoke) | https://github.com/gaia-solutions-on-demand/DFireDataset | CC0 1.0 on the repo LICENSE; README keeps PublicDataset* under the original providers | commit 3890a756b224855f4f7ef8d237a70bc1834a4714 (2026-10-18) | README rows: 1164 only fire, 5867 only smoke, 4658 both, 9838 none | not downloaded | NEEDS_HUMAN | 5 | vision-pretrain | OneDrive image link returned HTTP 401/403. Class index is not in utils.py. Also the eval set once the official split is on disk. | devenancio2022lowpower |
| D2.2 | FASDD | RGB image+boxes (fire, smoke) | UNVERIFIED | | | | | TODO | | | | |
| D2.3 | Smoke Detection IoT (Kaggle) | sensor time series | UNVERIFIED | | | | | TODO | | | | |
| D2.4 | NIST fire / smoke-alarm test data | sensor time series | UNVERIFIED | | | | | TODO | | | | |
| D2.5 | UCI gas sensor array sets | MOX gas time series | UNVERIFIED | | | | | TODO | | | | |
| D2.6a | Corsican Fire Database | RGB image | UNVERIFIED | | | | | TODO | | | | |
| D2.6b | BoWFire | RGB image | UNVERIFIED | | | | | TODO | | | | |
| D2.6c | MIVIA fire/smoke video | RGB video | UNVERIFIED | | | | | TODO | | | | |
| D2.6d | FIgLib / HPWREN | RGB wildfire camera | UNVERIFIED | | | | | TODO | | | | |
| D2.6e | Pyronear datasets | RGB wildfire camera | UNVERIFIED | | | | | TODO | | | | |
| D2.6f | Roboflow Universe fire/smoke (top 5) | RGB image+boxes | UNVERIFIED | | | | | TODO | | | | |
| D2.6g | Kaggle fire/smoke (top 5) | RGB image | UNVERIFIED | | | | | TODO | | | | |
| D2.7a | FLAME / FLAME 2 / FLAME 3 | aerial RGB+thermal | UNVERIFIED | | | | | TODO | | | | |
| D2.7b | Thermopile-array fire data (AMG8833/MLX90640) | low-res thermal | UNVERIFIED | | | | | TODO | | | | |
| D2.7c | MLX90614 data | single-point IR | UNVERIFIED | | | | | TODO | | | | |
| D2.8 | Image+sensor synchronized fire set | multimodal | UNVERIFIED (expected none) | | | | | TODO | | | | |

## Download-status values
`TODO · DOWNLOADING · DOWNLOADED_SUBSET · DOWNLOADED_FULL · NEEDS_HUMAN · NOT_FOUND · LICENSE_UNCLEAR · SKIPPED(reason)`
