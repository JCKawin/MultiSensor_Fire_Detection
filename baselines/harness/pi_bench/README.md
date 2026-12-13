# pi_bench

Runs on a Raspberry Pi 5. Do not run the timing scripts on the laptop and
report them as Pi numbers. The laptop-side joiner is `merge_pi_results.py`.

## Setup (Raspberry Pi OS, 64-bit)

```bash
sudo apt update
sudo apt install -y python3-venv python3-picamera2
python3 -m venv .venv
source .venv/bin/activate
pip install onnxruntime numpy opencv-python-headless psutil pyyaml
# optional, only if the NCNN builds you copied were exported for this Pi:
pip install ncnn
```

Copy ONNX files into `./models/` and describe each input in `models.yaml`
(see `models.yaml.example`).

The Pi 5 camera ribbon is a different connector from the Pi 4. Use the
official Pi 5 camera cable (22-pin to 15-pin) between the Pi 5 CSI port and
a Camera Module v2. Then:

```bash
rpicam-hello --timeout 2000
```

`bench_models.py` does not open the camera. A separate capture check is
enough to confirm the ribbon before any model run.

## Benchmark

```bash
python bench_models.py --models ./models --spec models.yaml --out pi_results.csv
```

20 warm-up inferences, then 200 timed inferences, batch 1, threads in
{1, 2, 4}. Columns: latency p50/p95/p99, peak RSS, CPU percent, and
`vcgencmd measure_temp` before and after each model.

## Power

INA219 or INA226 over I2C, sampled at 10 Hz:

```bash
pip install pi-ina219 smbus2
python power_log.py --mode ina219 --label yolov8n_int8 --seconds 30 --out power.csv
```

`pi-ina219` is the INA219 reader. INA226 uses the same CLI with
`--mode ina226` and the `adafruit-circuitpython-ina226` package
(`pip install adafruit-circuitpython-ina226 adafruit-blinka`).

USB power-meter mode is a stub until a serial protocol is filled in.
See `power_log.py`.

## Sleep / wake

Follow `sleep_wake_test.md`. Confirm that halt-and-wake works on the
installed Raspberry Pi OS version before treating those numbers as real.
