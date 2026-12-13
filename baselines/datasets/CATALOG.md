# DATASET CATALOG

Agent: update each row IN PLACE; add rows at the bottom. All names below are LEADS from memory (status UNVERIFIED until you open the page). Delete nothing; mark `NOT_FOUND`.

Columns: `ID | Name | Modality | URL (opened) | License | Version/hash | #samples | Size | Download status | Relevance 1-5 | Best use | Known problems | Citation key`

| ID | Name | Modality | URL | License | Version/hash | #samples | Size | Download status | Relevance | Best use | Known problems | Cite key |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D2.1 | D-Fire | RGB image+boxes (fire, smoke) | https://github.com/gaia-solutions-on-demand/DFireDataset | CC0 1.0 on the repo LICENSE; README keeps PublicDataset* under the original providers | commit 3890a756b224855f4f7ef8d237a70bc1834a4714 (2026-10-18) | README rows: 1164 only fire, 5867 only smoke, 4658 both, 9838 none | not downloaded | NEEDS_HUMAN | 5 | vision-pretrain | OneDrive image link returned HTTP 401/403. Class index is not in utils.py. Also the eval set once the official split is on disk. | devenancio2022lowpower |
| D2.2 | FASDD | RGB image+boxes (fire, smoke) | https://doi.org/10.57760/sciencedb.j00104.00103 | CC BY-SA 4.0 (JSON-LD on the ScienceDB page) | ScienceDB V9 / 9.0.0; GitHub README 1419f20b2627d0a3e992cab1a468caffe34f3f36 | page text: 122634 samples; CV 95314, UAV 25097, RS 2223 | 82125550221 bytes | PARTIAL | 4 | vision-pretrain | No per-zip URL in the HTML. Full pull deferred. GitHub bib adds Jian Li; ScienceDB creators do not. Article page not opened. | 10.1080/10095020.2024.2347922 |
| D2.3 | Smoke Detection IoT (Kaggle lead; Blattmann file) | sensor time series | https://github.com/Blatts01/ai-smokedetector | MIT on the repo LICENSE; the grant names software and documentation, so the data license is unclear | commit e1b9d33cbca5885e2bb68fe4467e6e6960eebf91; sha256 b30443d7f0d9cef79cd302cfc1dc30e169ad2cc7d2a8a2260d9f3bb84080e5f1 | 62630 rows; 100-row peek converted | 5407074 bytes | LICENSE_UNCLEAR | 3 | sensor-pretrain | No MQ-2, flame array, or MLX90614. Five mixed sessions and no scenario column. Kaggle reupload was not used. Author Neuton scores were not measured here. | blattmann2022hackster |
| D2.4 | NIST fire / smoke-alarm test data | sensor time series | https://www.nist.gov/el/fire/engineered-fire-safety/data-smoke-alarm-performance | NIST non-SRD employee-data statement at https://www.nist.gov/open/license (not copyrighted in the US; foreign rights reserved; AS IS) | roomdata.zip sha256 a36111dc32fa3915c9ac5274ed9df38e964b65832230086294eb52131142666f | 90 room files, 101173 rows; smoke-box zip, FR 4016, and FCD not downloaded | 1444346 bytes | DOWNLOADED_SUBSET | 3 | sensor-eval | No MQ-2, flame array, or MLX90614. Obscuration stays in %/ft. No per-sample fire bit. Cooking sessions are is_negative=1. | 10.6028/NIST.TN.1947 |
| D2.5 | UCI gas sensor array sets | MOX features and conductivity series | https://archive.ics.uci.edu/dataset/224/gas+sensor+array+drift+dataset ; https://archive.ics.uci.edu/dataset/322/gas+sensor+array+under+dynamic+gas+mixtures ; https://archive.ics.uci.edu/dataset/1081/gas+sensor+array+low-concentration | 224 and 322 each state CC BY 4.0 and a research-only donor sentence. 1081 states CC BY 4.0 only. Deed opened; legal code not fetched. | 1081 zip sha256 813ebb7d00ed9172114b68d27ab3213170d6c220b8b23907dce91e9838cd48ab. DOI landings not opened. | 224 page: 13910 measurements, not downloaded. 322 page: 4178504 instances, not downloaded. 1081 file: 90 lines, not converted. | 1081 zip 610209 bytes. 224 zip labeled 9.5 MB. 322 zip labeled 351.9 MB. | LICENSE_UNCLEAR | 2 | sensor-pretrain | Not fire sessions. 224 is a 128-d feature vector, not a time series. 322 uses TGS sensors, not MQ-2. 1081 includes MQ-135/137/138 and has no time column. Dataset 308 page not opened. | 10.24432/C5RP6W |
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

## Additional sets

| ID | Name | Modality | URL | License | Version/hash | #samples | Size | Download status | Relevance | Best use | Known problems | Cite key |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SB112 | Fire, smoke and gas leakage detection (SB112) | sensor time series | https://zenodo.org/records/6616632 | CC BY 4.0 (`license.id` cc-by-4.0). Deed opened 2026-12-14. Legal code not fetched. | v1, revision 2, published 2022-06-06. File hashes in datasets/uci_gas_checks.md. | 20 sessions, 44567 long rows | 1436409 bytes | DOWNLOADED_FULL | 3 | sensor-eval | Record does not name MQ-2. Flame is one raw float. Same-day sheets were not merged, so 2022-03-11 is split across train, val, and test. label_event stays -1. Onset is not timestamped. | 10.5281/zenodo.6616632 |
