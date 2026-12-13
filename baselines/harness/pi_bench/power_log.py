"""Log board power at 10 Hz.

INA219 uses the pi-ina219 package. INA226 uses adafruit-circuitpython-ina226.
USB power-meter mode is a stub: the serial protocol is not known until the
human names the meter.
"""

from __future__ import annotations

import argparse
import csv
import sys
import time
from pathlib import Path


def _open_ina219(shunt_ohms: float):
    try:
        from ina219 import INA219
    except ImportError as exc:
        raise SystemExit(
            "INA219 mode needs pi-ina219. Install with: pip install pi-ina219"
        ) from exc
    meter = INA219(shunt_ohms)
    meter.configure()
    return meter


def _read_ina219(meter) -> dict:
    return {
        "bus_voltage_v": meter.voltage(),
        "current_ma": meter.current(),
        "power_mw": meter.power(),
    }


def _open_ina226():
    try:
        import board
        import busio
        from adafruit_ina226 import INA226
    except ImportError as exc:
        raise SystemExit(
            "INA226 mode needs adafruit-circuitpython-ina226 and Blinka. "
            "Install with: pip install adafruit-circuitpython-ina226 adafruit-blinka"
        ) from exc
    i2c = busio.I2C(board.SCL, board.SDA)
    return INA226(i2c)


def _read_ina226(meter) -> dict:
    return {
        "bus_voltage_v": meter.bus_voltage,
        "current_ma": meter.current * 1000.0,
        "power_mw": meter.power * 1000.0,
    }


def _usb_stub() -> None:
    # TODO: read a USB power meter once the human provides the serial protocol
    # (baud, framing, and the field that carries watts). Do not guess a protocol.
    raise SystemExit(
        "USB power-meter mode is a stub. Add the meter protocol in power_log.py "
        "before using --mode usb."
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["ina219", "ina226", "usb"], default="ina219")
    parser.add_argument("--label", default="")
    parser.add_argument("--seconds", type=float, default=10.0)
    parser.add_argument("--hz", type=float, default=10.0)
    parser.add_argument("--shunt-ohms", type=float, default=0.1)
    parser.add_argument("--out", type=Path, default=Path("power.csv"))
    args = parser.parse_args()
    if args.hz != 10.0:
        print(f"warning: protocol asks for 10 Hz, got {args.hz}", file=sys.stderr)
    if args.mode == "usb":
        _usb_stub()
    if args.mode == "ina219":
        meter = _open_ina219(args.shunt_ohms)
        read = _read_ina219
    else:
        meter = _open_ina226()
        read = _read_ina226
    period = 1.0 / args.hz
    deadline = time.perf_counter() + args.seconds
    rows = []
    while time.perf_counter() < deadline:
        t0 = time.perf_counter()
        sample = read(meter)
        sample["t_s"] = time.time()
        sample["label"] = args.label
        rows.append(sample)
        remain = period - (time.perf_counter() - t0)
        if remain > 0:
            time.sleep(remain)
    if not rows:
        raise SystemExit("no samples captured")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} rows to {args.out}")


if __name__ == "__main__":
    main()
