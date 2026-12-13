# LONG RUNS (anything estimated > 2 h)

Agent: one row per deferred run. Do not start these; the human will schedule them.

| ID | Run | Est. hours | Exact command | Expected output path | Why deferred |
|---|---|---|---|---|---|
| D2.2 | Download FASDD V9 from Science Data Bank | well over 2 | No direct file URL was in the saved HTML. Resolve the three public zips on https://www.scidb.cn/en/detail?dataSetId=ce9c9400b44148e1b0a749f5c3eb0bda and save them under D:\fire-research-data\fasdd\ . Do not start until a per-zip size is known. Prefer FASDD_CV.zip only if it is the smaller computer-vision archive. | D:\fire-research-data\fasdd\ | JSON-LD size is 82125550221 bytes. The page does not offer a 2,000-image subset. E: is under the 15% floor, so the files go on D:. |
