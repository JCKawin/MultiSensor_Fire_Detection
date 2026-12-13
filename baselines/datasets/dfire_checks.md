# D-Fire checks (D2.1)

Opened 2026-12-14.

- Repository: https://github.com/gaia-solutions-on-demand/DFireDataset
- Pinned commit: `3890a756b224855f4f7ef8d237a70bc1834a4714` (2026-10-18, "Revise README for D-Fire dataset details and citations").
- README counts: only fire 1,164; only smoke 5,867; fire and smoke 4,658; none 9,838. Bounding boxes: fire 14,692; smoke 11,865. Sum of the four image rows is 21,527. The README also says "more than 21,000".
- Labels: YOLO, normalized coordinates. `utils/utils.py` at that commit converts pixel boxes and YOLO boxes. It does not name which class index is fire or smoke.
- License file at that commit: CC0 1.0. The preamble says the authors do not claim copyright over the images and release the collection under CC0. The same README says files whose names start with `PublicDataset` stay under the original providers (HPWREN / FIgLib, the FESB wildfire image and video databases, and the FireNet set). Those files are not cleared for redistribution by the CC0 text alone.
- Citation requested on the README: de Venâncio, Lisboa, and Barbosa, Neural Computing and Applications, 2022. Bib key `devenancio2022lowpower`.

## Download

The images are not in the git repository. The README points at OneDrive:

`https://1drv.ms/u/c/c0bd25b6b048b01d/EbLgD7bES4FDvUN37Grxn8QBF5gIBBc7YV2qklF08GCiBw`

A HEAD of that link redirected to `onedrive.live.com` and returned HTTP 403. The OneDrive shares API for the same URL returned HTTP 401. No archive was saved, so there is no SHA256 and no 100-image peek.

The Kaggle link on the README (`sayedgamal99/smoke-fire-detection-yolo`) was not used. It is a third-party packaging, and this machine has no Kaggle token.

Human steps are in `MANUAL_STEPS.md` under D2.1. Put the official archive on `D:\fire-research-data\dfire\` because E: is under the 15% free-space floor.
