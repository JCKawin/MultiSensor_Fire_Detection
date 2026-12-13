# UCI gas-sensor and SB112 checks (D2.5)

Opened 2026-12-14. The UCI drift set and the UCI dynamic-mixtures set were not downloaded. UCI 1081 was downloaded and counted, and it was not converted. The Zenodo SB112 record was downloaded in full and converted.

## UCI 224 — gas sensor array drift

- Page: https://archive.ics.uci.edu/dataset/224/gas+sensor+array+drift+dataset. Donated 2012-04-24. Creator Alexander Vergara. Citation on the page: Vergara, A. (2012). Gas Sensor Array Drift Dataset [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5RP6W. The DOI landing was not opened.
- The page says 13,910 measurements from 16 chemical sensors, discriminating six gases (Ammonia, Acetaldehyde, Acetone, Ethylene, Ethanol, Toluene) at 5 to 1000 ppmv, collected January 2007 to February 2011 at the ChemoSignals Laboratory, BioCircuits Institute, UC San Diego. Has Missing Values? No. Batch10.dat was updated 2013-10-14 to correct corrupted values in the last 120 lines.
- Each measurement is a 128-dimensional feature vector, not a raw time series: for each of 16 sensors, steady-state ΔR, normalized ΔR, and six exponential-moving-average features. Format is libsvm. Classes on the page: 1 Ethanol, 2 Ethylene, 3 Ammonia, 4 Acetaldehyde, 5 Acetone, 6 Toluene. Ten batches by month groups. The page prints SVM parameters and a rate table. Those rates were not measured here.
- Download link on the page: https://archive.ics.uci.edu/static/public/224/gas+sensor+array+drift+dataset.zip labeled "Download (9.5 MB)". Not downloaded.
- The same page says both of the following. Donor sentence: "The dataset can be used exclusively for research purposes. Commercial purposes are fully excluded." License section: Creative Commons Attribution 4.0 International, linking https://creativecommons.org/licenses/by/4.0/legalcode, with the page's own wording that sharing and adaptation are allowed for any purpose provided that appropriate credit is given. See `DECISIONS.md`. This conflict is why the zip was not downloaded.
- These are aggregated metal-oxide features. The page does not name MQ-2, a flame array, or MLX90614. Gas class was not mapped to `label_event`.

The concentration extension named on that page, https://archive.ics.uci.edu/dataset/270/gas+sensor+array+drift+dataset+at+different+concentrations, was not opened.

## UCI 322 — dynamic gas mixtures

- Page: https://archive.ics.uci.edu/dataset/322/gas+sensor+array+under+dynamic+gas+mixtures. Donated 2015-03-19. Creator Jordi Fonollosa. Citation on the page: Fonollosa, J. (2015). Gas sensor array under dynamic gas mixtures [Dataset]. UCI. https://doi.org/10.24432/C5WP4C. The DOI landing was not opened. The page names Fonollosa et al., Sensors and Actuators B, 2015. That paper was not opened.
- The page says 4,178,504 instances and 19 features. Two mixtures, ethylene with methane in air and ethylene with CO in air, each about 12 hours. Sixteen Figaro sensors, four each of TGS-2600, TGS-2602, TGS-2610, and TGS-2620. Not MQ-2. Heater voltage 5 V. Conductivity at 100 Hz. Chamber 60 ml, flow 300 ml/min. Concentration changes at random times in 80–120 s. Ranges on the page: ethylene 0–20 ppm, CO 0–600 ppm, methane 0–300 ppm.
- Columns on the page: time in seconds, methane or CO setpoint in ppm, ethylene setpoint in ppm, then 16 sensor channels. The page says readings convert to kOhms by 40.000/S_i. Files listed: ethylene_CO.txt 613.2 MB, ethylene_methane.txt 608.7 MB. Download labeled "Download (351.9 MB)": https://archive.ics.uci.edu/static/public/322/gas+sensor+array+under+dynamic+gas+mixtures.zip. Not downloaded.
- The same research-only donor sentence and the same CC BY 4.0 license section appear on this page. Not downloaded for that conflict and for the size.

A UCI search page, https://archive.ics.uci.edu/datasets?search=gas+sensor+array+under+dynamic+gas+mixtures, also listed dataset 308, "Gas sensor array under flow modulation", as 58 instances and 120.43K features. The dataset 308 page was not opened.

## UCI 1081 — low concentration

- Page: https://archive.ics.uci.edu/dataset/1081/gas+sensor+array+low-concentration. Donated 2024-11-16. Creators Fengchun Tian, Leilei Zhao, and Siyuan Deng, Chongqing University. Citation on the page: Tian, F., Zhao, L., & Deng, S. (2023). Gas sensor array low-concentration [Dataset]. UCI. https://doi.org/10.24432/C5CK6F. The DOI landing was not opened.
- License on this page is CC BY 4.0 only. The research-only donor sentence from datasets 224 and 322 is not on this page. The CC BY 4.0 deed https://creativecommons.org/licenses/by/4.0/deed.en was opened. The legal-code page was not fetched. `LICENSE.txt` is next to the zip.
- The page says 90 instances, 6 gases, 10 MOS sensors, no missing values. Gases: ethanol, acetone, toluene, ethyl acetate, isopropanol, n-hexane. Concentrations 50, 100, and 200 ppb, five samples each. Stages on the page: baseline 5 min, injection 10 min, cleaning 15 min, at 1 Hz, and the file provides baseline and injection only. Sensor order on the page: TGS2603, TGS2630, TGS813, TGS822, MQ-135, MQ-137, MQ-138, 2M012, VOCS-P, 2SH12, 900 points each. Not MQ-2.
- Download: https://archive.ics.uci.edu/static/public/1081/gas+sensor+array+low-concentration.zip, 610,209 bytes, SHA256 `813ebb7d00ed9172114b68d27ab3213170d6c220b8b23907dce91e9838cd48ab`. Inner `gsalc.csv` is 5,222,034 bytes, 90 lines, no header. Line 0 has 9002 fields and starts `ethanol,100ppb`. Labels in the file: ethanol, acetone, toluene, ethyl acetate, isopropanol, hexane, 15 each. The page says n-hexane; the file label is `hexane`. Concentrations: 100ppb 30, 200ppb 30, 50ppb 30.
- Not converted. There is no time column. Building `t_ms` from the page's 1 Hz description would invent a clock the file does not store. It is not a fire session.

## SB112 — fire, smoke, and gas leakage

- Record: https://zenodo.org/records/6616632. API: https://zenodo.org/api/records/6616632. Title "Fire, smoke and gas leakage detection Dataset". Published 2022-06-06, version v1, access right open, `license.id` `cc-by-4.0`. DOI https://doi.org/10.5281/zenodo.6616632. Concept DOI https://doi.org/10.5281/zenodo.6616631. Created 2022-06-06T12:04:20.635182+00:00, modified 2022-06-06T13:50:38.360635+00:00, revision 2.
- Creators, all Institute of Communication and Computer Systems (ICCS): Evangelos Maltezos (ORCID 0000-0002-3761-3631), Konstantinos Petousakis, Lazaros Karagiannidis, Aris Dadoukis, Eleftherios Ouzounoglou. Acknowledgments on the record: S4AllCities, Horizon 2020 grant 883522.
- The record says the files are from the Smart Building sensor system SB112 and tells readers to cite Maltezos et al., Information 2022, 13, 164, https://doi.org/10.3390/info13040164. That paper was not opened. The record does not name MQ-2. Sensor part numbers were not taken from anywhere else.
- Description on the record: excel files from 08/03/2022 to 11/03/2022. From 08/03 to 10/03/2022, continuous operation without physical triggering. On 11/03/2022 a physical trigger: burning paper 15–20 cm from the smoke and CO sensors; lighter gas 5–10 cm from the LPG/CNG sensors; a moving lighter flame 15–100 cm from the flame/IR sensor. Four columns: datetime, sensor type, unit, value. Cell timestamps are 2022-03-08 through 2022-03-11, which matches a day-first reading of those dates. They were not rewritten as August.
- Five files, sizes matching the API. This is the full record.

| File | Bytes | SHA256 |
|---|---|---|
| cng_sensor.xlsx | 285740 | 516eff563d63eca2c79e0916b2c3a65e9bbf24886a7c687f64a976ed81fa89fa |
| co_sensor.xlsx | 283050 | 57c4caf358510dc56d850935e2a437f6b2ddf068ec8fc5f0e3998a953e0b00f9 |
| flame_sensor.xlsx | 302801 | baa2ef3eb7abd7a689866232419adeb17e609fe37cdf906d2f114923be48be86 |
| lpg_sensor.xlsx | 283658 | 5524f8fe03fe52c1e5d83ccb8d6a3b5088fd09ef48a7ff73734052820368fed1 |
| smoke_sensor.xlsx | 281160 | c962f51c62d6030bfee4c767d63737b6351a44f109fa5d04dc2cb0989a09c115 |

Header on every sheet: `time`, `data_type`, `unit`, `data_value`. One type and one unit per sheet. Smoke, CO, LPG, and CNG use unit ppm. Flame uses `data_type` `Flame_presence` and unit string `raw values`. Mapped in `datasets/sb112/column_map.yaml`. Flame is `src:Flame_presence`, not `flame_ch0`.

`label_event` is −1, `label_severity` is null, and `t_onset_ms` and `t_alarm_ref_ms` are empty. The record does not timestamp the trigger inside 2022-03-11. Sheets dated 2022-03-11 have `is_negative=0` and scenario `paper-burn and lighter exposure`. Sheets dated 2022-03-08, 2022-03-09, and 2022-03-10 have `is_negative=1` and scenario `no physical trigger`. The first smoke value on 2022-03-11 is 13.50896 ppm, close to the first smoke value on 2022-03-08 (14.61127 ppm). That is not evidence that the smoke channel shows the paper burn.

Median consecutive step is 20.000 s except CO on 2022-03-11, whose median is 19.990 s. No session has a gap greater than 5 times its median step. `t_ms` is milliseconds from the first timestamp of that sheet.

| Sensor | 2022-03-08 n / duration_s | 2022-03-09 | 2022-03-10 | 2022-03-11 |
|---|---|---|---|---|
| cng | 2035 / 40864 | 2494 / 50101 | 4292 / 86388 | 84 / 1700 |
| co | 2036 / 40858 | 2470 / 49594 | 4300 / 86385 | 85 / 1680 |
| flame_presence | 2035 / 40862 | 2492 / 50065 | 4299 / 86386 | 92 / 1821 |
| lpg | 2035 / 40864 | 2492 / 50059 | 4292 / 86389 | 85 / 1842 |
| smoke | 2036 / 40858 | 2522 / 50594 | 4299 / 86385 | 92 / 1822 |

Data rows sum to 44,567 long rows across 20 sessions. Fifteen sessions are `is_negative=1` and five are `is_negative=0`.

Split is by sheet, seed 42, largest remainder of 70/15/15 after `random.Random(42).shuffle` of the session ids in Python 3.11. The script appended sessions in sorted workbook order (cng, co, flame, lpg, smoke) and workbook sheet order. Counts are train 14, val 3, test 3. The assignment is `datasets/sb112/session_index.csv`. Do not shuffle again. Same-day sheets were not kept together, so 2022-03-11 is split: `sb112_cng_2022-03-11` is test, `sb112_co_2022-03-11` is val, and the flame, LPG, and smoke sheets from that day are train.

`sb112_smoke_2022-03-11` has 92 timestamps, `t_ms` 0, and `gas_smoke` 13.508959770202637. `harness/tests/test_loader_sb112.py` loads 10 samples from that file and skips when the parquet is absent.

No temperature, humidity, MQ-2, five-channel flame array, or MLX90614 column is in these workbooks. Relevance of SB112 is 3. Best use is sensor-eval because the record states which days had a physical trigger, while the sample label stays unlabeled.

## MQ search hits not opened

These two queries were run on 2026-12-14. The result URLs below were not opened, so sizes, licenses, and row counts from the search snippets are not recorded here.

- `MQ-2 dataset`
- `MQ series sensor dataset fire`

Result URLs, all UNVERIFIED: https://zenodo.org/records/17587434, https://www.kaggle.com/datasets/thehanyss/mq-sensors-for-electronic-nose-system, https://ieee-dataport.org/documents/11-vocs-dataset-g919-electronic-nose, https://zenodo.org/records/17285312, https://ieee-dataport.org/documents/array-gas-sensors-data, https://github.com/TakMashhido/Gas-Sensors-Measurements-Dataset, https://doi.org/10.17632/zkwgkjkjn9, https://zenodo.org/records/13283893, https://www.kaggle.com/datasets/ghadeersuliman/vehicle-gas-and-fire-dataset, https://www.mdpi.com/2571-6255/5/1/11, https://doi.org/10.17632/npk2zcm85h, https://data.mendeley.com/datasets/yghykzm4km. None of these was downloaded. The 3 GB-class multimodal archive was not fetched as this subset.
