"""Join Pi timing CSV with a laptop timing CSV.

Laptop columns: model, threads, lat_p50_ms
Pi columns: model, threads, lat_p50_ms (as written by bench_models.py)

Writes results/pi_vs_laptop.csv with the ratio pi_p50 / laptop_p50.
Rows that do not match on (model, threads) are kept and flagged.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


def _index(path: Path) -> dict[tuple[str, str], dict]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    return {(row["model"], str(row["threads"])): row for row in rows}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pi", type=Path, required=True)
    parser.add_argument("--laptop", type=Path, required=True)
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parents[2] / "results" / "pi_vs_laptop.csv",
    )
    args = parser.parse_args()
    pi = _index(args.pi)
    laptop = _index(args.laptop)
    keys = sorted(set(pi) | set(laptop))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "model",
                "threads",
                "pi_lat_p50_ms",
                "laptop_lat_p50_ms",
                "pi_over_laptop",
                "flag",
            ],
        )
        writer.writeheader()
        for model, threads in keys:
            pi_row = pi.get((model, threads))
            laptop_row = laptop.get((model, threads))
            pi_ms = float(pi_row["lat_p50_ms"]) if pi_row else None
            laptop_ms = float(laptop_row["lat_p50_ms"]) if laptop_row else None
            if pi_ms is None or laptop_ms is None or laptop_ms == 0:
                ratio = ""
                flag = "MISSING_SIDE"
            else:
                ratio = f"{pi_ms / laptop_ms:.4f}"
                flag = ""
            writer.writerow(
                {
                    "model": model,
                    "threads": threads,
                    "pi_lat_p50_ms": "" if pi_ms is None else pi_ms,
                    "laptop_lat_p50_ms": "" if laptop_ms is None else laptop_ms,
                    "pi_over_laptop": ratio,
                    "flag": flag,
                }
            )
    print(f"wrote {len(keys)} rows to {args.out}")


if __name__ == "__main__":
    main()
