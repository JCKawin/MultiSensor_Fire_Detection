# FASDD checks (D2.2)

Opened 2026-12-14. No images were downloaded.

- Dataset page: https://www.scidb.cn/en/detail?dataSetId=ce9c9400b44148e1b0a749f5c3eb0bda (DOI https://doi.org/10.57760/sciencedb.j00104.00103 redirects there).
- JSON-LD on that page: license `https://creativecommons.org/licenses/by-sa/4.0/`, version `9.0.0`, `conditionsOfAccess` `PUBLIC`, `datePublished` 2022-08-02, size `82125550221` bytes (76.49 GiB).
- Creators on that JSON-LD: Ming Wang, Peng Yue, Liangcun Jiang, Dayu Yu, Tianyu Tuo, all affiliated with Wuhan University. Jiang is also listed with Wuhan University of Technology. Jian Li is not in that creator list.
- Counts in the page text: 122,634 samples (70,581 positive, 52,073 negative); 113,154 flame instances and 73,072 smoke instances. FASDD_CV 95,314 samples (73,297 fire instances, 53,080 smoke instances). FASDD_UAV 25,097 samples. FASDD_RS 2,223 samples. CV image width 78 to 10,600 pixels, height 68 to 8,858. The same paragraph says the files are `FASDD_CV.zip`, `FASDD_UAV.zip`, and `FASDD_RS.zip`, with YOLO, VOC, COCO, and TDML labels, plus a `FASDD_RS_SWIR` folder. Per-zip sizes and direct file URLs were not in the saved HTML.
- GitHub README at commit `1419f20b2627d0a3e992cab1a468caffe34f3f36` (2026-08-19) asks for this citation: Wang, Yue, Jiang, Yu, Tuo, and Li, Geo-spatial Information Science 28(2) 511–526, 2025, DOI 10.1080/10095020.2024.2347922. That article page was not opened. The same commit replaced an older README citation that said Scientific Data, 2024.

The full archive is past a 2,000-image subset and past a 2-hour download, so it is listed in `TODO_LONG_RUNS.md` and was not started. Overlap with D-Fire is still unchecked (D2.9).
