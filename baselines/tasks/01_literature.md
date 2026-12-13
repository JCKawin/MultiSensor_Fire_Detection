# TASK 01 — LITERATURE (rows L1.1–L1.8)

## Files you create
- `literature/papers.bib` — BibTeX, one entry per verified paper. Key format `firstauthorYEARkeyword` (e.g. `kang2017neurosurgeon`).
- `literature/reading_table.csv` — columns EXACTLY:
  `key,title,authors,year,venue,link,category,what_is_split_or_fused,modalities,hardware,metrics,open_code,relevance_to_me,verified`
  (`verified` = `yes` only if you opened the landing page/DOI this session; else `UNVERIFIED`.)
- `literature/gap_analysis.md` — see L1.8.

## Procedure per row
For each topic below: (1) run EVERY listed query on Google Scholar, arXiv, Semantic Scholar (and IEEE Xplore/ACM DL abstracts where reachable); (2) open the landing page of each candidate; (3) add to bib + table only if verified; (4) for each seed paper also find the 5 most relevant papers that cite it, published 2023–2026; (5) stop at 20 min per row and record how many papers you captured. Minimum target: 15 verified entries per row (L1.1–L1.6).

### L1.1 Split / collaborative inference
Seeds (verify existence, exact title, venue): Neurosurgeon (Kang et al., ASPLOS 2017); DDNN (Teerapittayanon et al., 2017); Edgent (Li et al.); BottleNet++ (Shao & Zhang); SPINN (Laskaridis et al.); BranchyNet; Matsubara et al. survey "Split Computing and Early Exiting…".
Queries: `split computing deep learning survey`, `collaborative inference device edge`, `feature compression split inference`, `task-oriented communication edge inference`, `early exit edge inference 2024`, `microcontroller offloading to single-board computer inference`.

### L1.2 Cascades / wake-up / event-triggered
Queries: `cascaded inference sensor-triggered camera`, `always-on sentinel low power wake-up heavy model`, `visual wake words`, `model cascade edge energy`, `send-on-delta event-based reporting`, `event-triggered sensing data reduction IoT survey`, `two-stage fire detection low power gate`.

### L1.3 Multimodal fusion
Seeds: MMTM (Joze et al., CVPR 2020); MBT "Attention Bottlenecks for Multimodal Fusion"; Perceiver IO; FiLM; ImageBind; Baltrušaitis et al. survey.
Queries: `multimodal fusion sensor and image fire`, `intermediate fusion CNN time series`, `cross-attention fusion low-dimensional sensor`, `late vs intermediate fusion comparison small dataset`.

### L1.4 TinyML
Seeds: TensorFlow Lite Micro; MCUNet / MCUNetV2 / MCUNetV3; MLPerf Tiny; Edge Impulse; microTVM; ESP-DL/ESP-NN docs.
Queries: `TinyML ESP32-S3 inference benchmark`, `microcontroller anomaly detection sensor streams`, `on-device training microcontroller`, `TinyML survey 2024`.

### L1.5 Fire/smoke vision
Seeds: Chen et al. 2004 color-rule fire detection; Celik & Demirel; Töreyin et al.; Foggia et al. multi-expert; Muhammad et al. (IEEE Access 2018, TSMC 2019); FireNet (Jadon et al.); InceptionV3-onFire; D-Fire (de Venâncio et al.).
Queries: `fire detection YOLO lightweight`, `smoke detection transformer`, `fire detection edge Raspberry Pi`, `RT-DETR fire`, `fire smoke detection survey 2024`, `fire detection foundation model zero-shot`.

### L1.6 Multi-sensor / IoT / thermal fire, robotics
Queries: `multi-sensor fire detection machine learning gas temperature humidity`, `MQ-2 fire detection`, `flame sensor array direction localization`, `thermopile array fire detection`, `autonomous firefighting robot ESP32`, `firefighting robot arm suppression vision`, `IoT fire alarm sensor fusion LSTM`.

### L1.7 Standards and frameworks (cite only, no paywalled downloads)
Record title, number, scope, URL for: EN 54-5, EN 54-7, EN 54-10, EN 54-20, EN 54 test fires TF1–TF8, UL 268, NFPA 72. Frameworks: OpenAMP/RPMsg, micro-ROS, Firmata, Zephyr IPC, Arduino Portenta X8 RPC, ESPHome. Add as `@misc` with URL and access date. Put them in category `standard` / `framework`.

### L1.8 Gap analysis
Create `literature/gap_analysis.md` containing:
1. A matrix. Rows = the 15 closest prior works you found. Columns EXACTLY: `work | (a) MCU-side sensing+aiming autonomy | (b) wakes a sleeping MPU | (c) multimodal fire fusion | (d) hardware-agnostic MCU–MPU API | hardware | open code`. Cells = `yes`/`no`/`partial` + a 5-word justification, each backed by a bib key.
2. A paragraph titled "Nearest prior art" naming the 3 closest works and saying exactly which of (a)–(d) each lacks.
3. A paragraph titled "Risk to novelty" stating honestly any work that already covers two or more of (a)–(d).
Do NOT soften conclusions. If nothing covers (a)+(b) together for fire, say "none found in N searches" and list the queries you ran.
