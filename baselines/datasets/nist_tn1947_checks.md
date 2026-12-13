# NIST fire / smoke-alarm checks (D2.4)

Opened 2026-12-14. The downloaded subset is the room time-series zip from the NIST TN 1947 compilation. The smoke-box zip, the FR 4016 spreadsheets, and the Fire Calorimetry Database files were not downloaded.

## TN 1947 room series

- Page: https://www.nist.gov/el/fire/engineered-fire-safety/data-smoke-alarm-performance. Created December 14, 2016, updated January 30, 2026. Contact Thomas Cleary. It describes a compilation referenced in NIST TN 1947.
- DOI https://doi.org/10.6028/NIST.TN.1947 redirects to https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1947.pdf. That PDF was not read, so the report's author list is not recorded here.
- Room zip: https://www.nist.gov/document/roomdatazip. The page says "zip file/2.4 MB". The downloaded file is 1,444,346 bytes, SHA256 `a36111dc32fa3915c9ac5274ed9df38e964b65832230086294eb52131142666f`. It is a zip of 90 TSV files under `Room Data/`, 101,173 data rows, 545 to 2,268 rows per file.
- Summary workbook: https://www.nist.gov/document/summarynistsmokeboxroomresultsxlsx, 89,770 bytes, SHA256 `7b5a958d4101cea4d73e0d22c9329c372d1f22d71e64e5c23bd304f1d61384d0`.
- License file is not in the zip. https://www.nist.gov/open/license section "Fair Use of Other NIST Data/Works" was opened and copied to `LICENSE.txt`. It is the NIST statement for employee-created data that is not Standard Reference Data: not copyrighted in the United States under 17 USC 105, possibly subject to foreign copyright, AS IS, with a royalty-free grant to the extent NIST holds foreign rights. These files are not marked SRD on the download page.

The page says each room file is tab-delimited. The first row is a date and time stamp, then a header. In these 90 files the first line is the header, not a date stamp. Columns match the page: Counter (s), CO2 (vol %), CO (ppm vol), T probe (deg C), Rel Hum (%), Range (kW), HCN (ppm vol), TC #1 through TC #4 (deg C), MIC (pA), Trans (%), and obscuration. Sixty headers say `Obsc (%/ft)` and thirty say `Obsc (%/ft) smoothed`. Both are stored as `src:Obsc_pct_per_ft`. The canonical id `smoke_obsc_pct_per_m` was not used. The page computes obscuration from a 5.00 ft path, and the values were not converted to per meter.

The page says the counter is seconds from the start, and that background scans of MIC, transmittance, and obscuration are recorded before the experiment. Eighty-nine files start at counter −60. `ToastG2T2.tsv` starts at −59 and ends at 557 (duration 616 s in the index). Empty cells are missing: on `SFoamG5T1.tsv` the first 60 rows have MIC, transmittance, and obscuration only. Missing cells were not written as sensor rows. `t_ms` is `(counter - file minimum) * 1000`, so it stays non-negative. Twenty-three files have at least one counter step other than 1 s. The steps printed while scanning were 2 s, except `FryHBG2T2.tsv`, whose printed step was 12 s. Every gap was not listed.

There is no per-sample fire bit. `label_event` is −1 and `label_severity` is null. `t_onset_ms` and `t_alarm_ref_ms` are empty. The workbook's alarm-time columns were not copied.

The room sheets of the workbook put these names on the same header row as the filename patterns. The data page itself also says `FFoamG1T1` is the first flaming polyurethane foam experiment.

| Prefix | Workbook name | Files | is_negative |
|---|---|---|---|
| FFoam | Flaming Polyurethane Foam | 15 | 0 |
| SFoam | Smoldering Polyurethane Foam | 15 | 0 |
| BHB | Broiling Hamburgers | 15 | 1 |
| FryHB | Frying Hamburger | 15 | 1 |
| SF | Stir-frying Vegetables | 15 | 1 |
| Toast | Toasting Bread | 15 | 1 |

Cooking sessions are `is_negative=1` because those workbook names are not fire tests. Foam sessions are `is_negative=0`.

Split is by file, seed 42, largest remainder of 70/15/15 after `random.Random(42).shuffle` of the sorted session ids in Python 3.11. Counts are train 63, val 14, test 13. The assignment is `datasets/nist_tn1947/session_index.csv`. Repeats of one setup (`G1T1`, `G1T2`, `G1T3`) were not kept in the same split. Do not shuffle again.

The converted sessions are under `datasets/processed/nist_tn1947/`. `nist_tn1947_FFoamG1T1` has 665 timestamps and 8,045 long rows. Its first timestamp has only MIC, transmittance, and obscuration. `harness/tests/test_loader_nist_tn1947.py` loads 10 samples from that file and skips when the parquet is absent.

No MQ-2, flame-array channel, or MLX90614. Relevance is 3. Best use is sensor-eval because the session scenario is the test type.

## Located and not downloaded

- The same data page links a smoke-box zip it describes as 1.4 MB. Not downloaded.
- FR 4016, https://www.nist.gov/el/nist-report-test-fr-4016, opened. Manufactured-home series, February 2005, Richard D. Peacock, Jason D. Averill, Richard W. Bukowski, and Paul A. Reneke. The page says 27 tests (numbers 1–15 and 30–41) with time-varying CO, CO2, O2, smoke obscuration, and temperature, and it links one CSV per test. Scenarios named on the page include a smoldering or flaming chair, a smoldering or flaming mattress, and a cooking-oil fire. Those CSVs were not downloaded. The same page says a two-story series of nine tests is in FR 4017. That page was not opened.
- Fire Calorimetry Database landing https://www.nist.gov/laboratories/tools-instruments/fire-calorimetry-database-fcd opened. Created November 23, 2020, updated March 13, 2025. NFRL calorimeters for fires from 50 kW to 20,000 kW. Specimens include single items, furnished rooms, controlled burners, and fuels of unknown composition. The user guide PDF https://www.nist.gov/document/fcd-user-guide-pdf was opened (revised 10/23/2020, M. Bundy, 4 pages). It says time series are CSV files at 1 second intervals, with ignition and fire-out markers, and it cites https://doi.org/10.18434/mds2-2314 and NIST TN 2077, https://doi.org/10.6028/NIST.TN.2077. The PDR page https://data.nist.gov/od/id/mds2-2314 returned a shell with no file list. No FCD file was downloaded.
