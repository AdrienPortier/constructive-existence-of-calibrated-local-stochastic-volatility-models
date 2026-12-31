"""Summarize measured calibration times at common accuracy thresholds."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path
from statistics import median


CASES = {
    "FR1": (0.01, 0.10),
    "Berg2": (2.0, 3.0),
    "Heston": (2.0, 3.0),
    "Rough7": (2.0, 3.0),
    "Rough9": (2.0, 3.0),
}
REFERENCES = ("error_coarse", "error_fine", "error_extrapolated")
METHODS = (
    "Lattice", "PDE", "PDE + correction", "Factor grid", "Fast conditional density",
    "Resolvent variant", "Kernel", "Normal weights", "Bins",
)


def configurations(path):
    grouped = defaultdict(list)
    with path.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            grouped[row["case"], row["method"], row["setting"]].append(row)

    data = defaultdict(list)
    for (case, method, setting), rows in grouped.items():
        errors = [100.0 * median(float(row[column]) for row in rows) for column in REFERENCES]
        seconds = median(float(row["seconds"]) for row in rows)
        minimum_mass = min((float(row["raw_min_mass"]) for row in rows if row["raw_min_mass"]), default=0.0)
        data[case, method].append((seconds, max(errors), setting, errors, minimum_mass))
    return data


def fastest(configs, tolerance):
    return min((config for config in configs if config[1] <= tolerance), default=None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).resolve().parents[1] / "data" / "benchmark-runs.csv")
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--tolerance", type=float, nargs="+", help="Thresholds in percent of relative leverage error")
    args = parser.parse_args()
    data = configurations(args.data)
    for case in (args.case,) if args.case else CASES:
        for tolerance in args.tolerance or CASES[case]:
            print(f"\n{case}, tolerance {tolerance:g}%")
            for method in METHODS:
                configs = data[case, method]
                result = fastest(configs, tolerance)
                if result:
                    duration, error, setting, _, mass = result
                    print(f"  {method:24s} {duration:7.3f} s  E+ {error:7.4f}%  {setting}", end="")
                    print(f"  raw min mass {mass:.1e}" if mass < -1e-12 else "")
                elif configs:
                    print(f"  {method:24s} threshold unachieved, best E+ {min(c[1] for c in configs):.4f}%")


if __name__ == "__main__":
    main()
