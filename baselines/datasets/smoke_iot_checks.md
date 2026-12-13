# Smoke Detection IoT checks (D2.3)

Opened 2026-12-14. The file of record is Stefan Blattmann's `data/final.csv`, not a Kaggle reupload.

- Repo: https://github.com/Blatts01/ai-smokedetector commit `e1b9d33cbca5885e2bb68fe4467e6e6960eebf91` (2022-08-02T06:46:17Z, message `remove unsed featrues`, author login Blatts01). Parent `957f6b3eef58cd3ffa1cf2b934f090ff686f29fd`. Blob sha of `data/final.csv` is `12754c81a14b0f2098fee1fea4400a97975bef53`. GitHub API size 5,407,074 matches the download.
- File URL: https://raw.githubusercontent.com/Blatts01/ai-smokedetector/e1b9d33cbca5885e2bb68fe4467e6e6960eebf91/data/final.csv
- Local copy: `D:\fire-research-data\smoke_iot\final.csv`, junctioned at `datasets/raw/smoke_iot`. SHA256 `b30443d7f0d9cef79cd302cfc1dc30e169ad2cc7d2a8a2260d9f3bb84080e5f1`. 5,407,074 bytes. 62,630 data rows, LF line endings, 0 NaN in every column.
- Project page: https://www.hackster.io/stefanblattmann/real-time-smoke-detection-with-ai-based-sensor-fusion-1086e6. Header line: Published August 3, 2022, © MIT, link `http://opensource.org/licenses/MIT`.
- Repo `LICENSE` is the MIT license, copyright 2022 Stefan Blattmann. The grant says "this software and associated documentation files". No separate data license was found. Kaggle `deepcontractor/smoke-detection-dataset` was opened: JSON-LD license name is "Other (specified in description)" and the URL is empty. That page was not used as the file. CC0 claims on other reuploads were not copied onto this record.
- Decision: `LICENSE_UNCLEAR`. The full CSV stays on disk for the checksum and these checks. Only the first 100 data rows were converted. See `DECISIONS.md`.

## What the file is

Header in the downloaded file, in this order:

`Temperature[C], Humidity[%], TVOC[ppb], eCO2[ppm], Raw H2, Raw Ethanol, Pressure[hPa], PM1.0, PM2.5, NC0.5, NC1.0, NC2.5, Fire Alarm, CNT, UTC`

The Hackster page prints a different header, with `Fire Alarm, CNT, UTC` before the NC columns, and its pasted rows have 16 fields. The first pasted UTC on that page is 1654463338. This file's earliest UTC is 1654712187. The page's sample is not this file. `FireLogger/FireLogger.ino` at the same commit writes `Pizza Alarm` between `Fire Alarm` and `CNT`. `final.csv` has no pizza column. The sketch's last field is `loopCnt` again, while this file's `UTC` column holds unix seconds. The sketch is evidence of the sensor wiring and of the NC subtraction below. It is not a byte-level writer of this CSV.

Hardware named on the Hackster page: Arduino Nicla Sense ME (BME688, BMP390, BHI260AP, BMM150), external BMP388, Sensirion SPS30, SHT31, SGP30, and a GNSS board. The sketch writes SHT31 temperature and humidity, SGP30 TVOC / eCO2 / raw H2 / raw ethanol, `bmp388.pressure / 100.0`, and SPS30 mass and number fields. There is no MQ-2, no flame-array channel, and no MLX90614. Relevance is 3 for that reason. Best use is sensor-pretrain. It is not a fusion set.

Hackster describes PM1.0 as particulate matter of size < 1.0 µm and PM2.5 as the 1.0 µm to 2.5 µm bin, and NC as number concentration in those size classes. Neither page names µg/m³ or #/cm³. The Sensirion `sps30.h` URLs tried this session returned HTTP 404, so `pm1`, `pm25`, and the NC units are `unknown`. The sketch writes `m.nc_0p5`, `(m.nc_1p0 - m.nc_0p5)`, and `(m.nc_2p5 - m.nc_1p0)`.

The page says the sample rate is 1 Hz, "nearly 60.000 readings", and "more than 50.000 samples". This file has 62,630 data rows. Median UTC step is 1 second. Of 62,629 consecutive differences, 62,625 are exactly 1, three are forward gaps, and one is negative. Jitter on the 1-second steps is 0.

`Fire Alarm` is a per-sample binary label: 44,757 ones and 17,873 zeros. The page says 1 means a fire is there. It is not a 0–3 severity. `label_severity` is null. The page also says the author's Neuton models scored 0.996113 (32-bit) and 0.989032 (8-bit), with a final model of 101 bytes RAM, 958 bytes flash, and about 360 µs on the Nicla Sense ME. Those are the page's numbers. They were not measured here.

Ranges in this file: temperature −22.01 to 59.93 °C (12,024 rows below 0, 2,945 below −10); humidity 10.74 to 75.2 (none outside 0–100); TVOC 0 to 60,000 (2,698 zeros); eCO2 400 to 60,000 (31,922 values equal 400); raw H2 10,668 to 13,803; raw ethanol 15,317 to 21,410; pressure 930.852 to 939.861; PM1.0 0 to 14,333.69; PM2.5 0 to 45,432.26. Rows were not edited.

## Sessions

A new session starts at row 0 and wherever the UTC step is greater than 5 seconds or negative. That is the same four cut points as the CNT decreases (CNT falls at rows 24994, 49988, 51142, and 56886). File order is not time order. No scenario column exists, so scenario is `unlabeled`. Every session contains both labels, so none has `is_negative=1`.

| Session | File rows | UTC start (UTC) | UTC end (UTC) | Rows | Duration s | Alarm 0 | Alarm 1 | Flips | First 1 at row |
|---|---|---|---|---|---|---|---|---|---|
| smoke_iot_s0001 | 0–24993 | 2022-06-09T00:08:51Z | 2022-06-09T07:05:24Z | 24994 | 24993 | 3178 | 21816 | 1 | 3178 |
| smoke_iot_s0002 | 24994–49987 | 2022-06-09T07:55:43Z | 2022-06-09T14:52:16Z | 24994 | 24993 | 3178 | 21816 | 1 | 3178 |
| smoke_iot_s0003 | 49988–51141 | 2022-06-10T23:16:45Z | 2022-06-10T23:35:58Z | 1154 | 1153 | 33 | 1121 | 1 | 33 |
| smoke_iot_s0004 | 51142–56885 | 2022-06-08T18:16:27Z | 2022-06-08T19:52:10Z | 5744 | 5743 | 5742 | 2 | 2 | 3 |
| smoke_iot_s0005 | 56886–62629 | 2022-06-13T12:45:08Z | 2022-06-13T14:20:51Z | 5744 | 5743 | 5742 | 2 | 2 | 3 |

s0001 versus s0002, and s0004 versus s0005, share length and alarm-run shape. They are not copies. Max absolute difference across the non-UTC columns is 49.02 and 81.566.

Split is by session, seed 42, largest remainder of 70/15/15 on the five ids after `random.Random(42).shuffle` in Python 3.11. Counts are 3/1/1. Frozen assignment: train s0004, s0002, s0003; val s0005; test s0001. This assignment is the record. Do not shuffle again.

## Peek

`datasets/processed/smoke_iot/sessions/smoke_iot_s0001_peek.parquet` holds the first 100 data rows only (1,300 long-format rows, 13 channels). SHA256 `cc47c8c58b705d69c7f6e6891330c9b41ef0f3d1abcabc3c0e44a8907ccb50a1`. Those rows are all `Fire Alarm` 0, `t_ms` 0 through 99000, split `test`, because they are the start of s0001. The parent onset at row 3178 is not in the peek, so `t_onset_ms` is empty. `t_alarm_ref_ms` is empty because the file has no separate alarm reference. The other 62,530 rows were not converted.

`harness/tests/test_loader_smoke_iot.py` loads 10 samples from that parquet and skips when the gitignored file is absent.
