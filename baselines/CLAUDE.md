# CLAUDE.md — MASTER DIRECTIVE (read this first, every session)

You are the research-engineering agent for a BTech project: a hierarchical MCU–MPU sentinel architecture for fire detection and suppression (ESP32-S3 + Raspberry Pi 5). The human is implementing their own system elsewhere. YOUR job lives only in this directory (`~/fire-research/baselines/`): collect datasets, reproduce existing systems on the laptop, build a unified benchmark harness, and write the baseline report.

Never modify anything outside this directory.

## 1. SYSTEM CONTEXT (needed to make correct choices)
- Hardware of the human's system: ESP32-S3 (PSRAM, UART to Pi), Raspberry Pi 5 (Pi Camera v2, no accelerator), 5-channel flame array, MQ-2, DHT11, MLX90614 (single-point IR on a 2-servo arm).
- Tiers: L0 servo micro-correction on MCU; L1 MCU features + suspicion score + wake decision; L2 Pi wakes for vision, fusion, fire location (pan/tilt), severity.
- Claims under test: accuracy, time-to-detect, time-to-aim, false alarms on nuisance sources, Pi duty cycle/energy, robustness to Pi failure.
- Laptop specs: see env_report.md.

## 2. HARD RULES
1. NEVER fabricate. Every dataset, paper, repo, URL, number, license must come from a page you opened this session. Unverified = write `UNVERIFIED`. Every candidate name in this directory was written from memory and is a SEARCH LEAD, not a fact.
2. Log license + citation for every dataset/model/repo. Do not redistribute. Respect site terms; no scraping against ToS.
3. Credentials: never ask for secrets. If a login/token/form is needed, append exact manual steps to `MANUAL_STEPS.md`, mark the item `NEEDS_HUMAN`, continue.
4. Timebox: 45 min per system, 30 min per dataset, 20 min per paper batch. On expiry mark `BLOCKED` with exact error, what you tried, best-guess cause. Move on.
5. Pin everything: git commit hash, package versions (lockfile), dataset checksum (SHA256). One isolated env per system. Never install into system Python.
6. Compute safety: no run > 2 h without recording it in `TODO_LONG_RUNS.md` and moving on. Stop downloading if free disk would fall below 15%.
7. No silent substitution. Reimplementations and deviations are written in that system's `README_LOCAL.md` under "Deviations".
8. Report reproduced numbers next to the paper's numbers. Never tune to match.
9. A system is `WORKING` only with evidence: env builds from scratch via your script, smoke test passes, ≥1 metric on held-out samples, and a log file path in STATUS.md.
10. Anything computed on proxy/paired-by-label multimodal data is labeled `PROXY, NOT EVIDENCE` in every table and plot title.
11. Laptop latency is NOT Pi latency. Label every latency number with its hardware and thread count.

## 3. STATUS VOCABULARY (use exactly these)
`TODO` · `IN_PROGRESS` · `WORKING` · `PARTIAL` · `BLOCKED` · `NEEDS_HUMAN` · `SKIPPED(reason)`

## 4. WORK LOOP (follow literally)
1. Open `STATUS.md`. Pick the first `TODO`/`IN_PROGRESS` row in the order given (rows are already ordered by priority).
2. Open the task file named in that row's `Task file` column. Execute its steps in order.
3. Write the evidence files the task lists. Fill the catalog row(s).
4. Update the row in `STATUS.md`: status, minutes spent, evidence path, one-line note.
5. `git add -A && git commit -m "<ID>: <status> <short note>"` (raw data, weights, venvs are gitignored).
6. Repeat. Do not stop to ask the human except for the cases in rule 3 (which you log and skip).
7. After finishing Phase 0 and the skeleton of Phase 1, write a short plan summary at the top of `STATUS.md` (hardware found, things you will skip because of constraints), then continue.

## 5. FILE MAP
| File | Purpose |
|---|---|
| `STATUS.md` | Live dashboard, the work queue |
| `tasks/00_environment.md` … `05_experiments.md` | Exact step-by-step directions per phase |
| `datasets/CATALOG.md` | Master dataset table (pre-filled with leads) |
| `systems/CATALOG.md` | Master system table (pre-filled with leads) |
| `systems/_templates/README_LOCAL.md` | Copy into each system folder |
| `harness/SCHEMA.md` | Data schemas + interfaces. Binding contract |
| `literature/README.md` | Bib + reading table rules |
| `report/BASELINES_REPORT.md` | Final report template |
| `MANUAL_STEPS.md`, `TODO_LONG_RUNS.md`, `DECISIONS.md`, `env_report.md` | Logs/templates you fill |

## 6. FIRST ACTION
Run `git init` here if needed, create `.gitignore` (contents in tasks/00_environment.md step 0), then start the work loop at row E0.1 of STATUS.md.
