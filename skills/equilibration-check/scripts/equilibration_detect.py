#!/usr/bin/env python3
"""Detect the equilibrated region of an MD time series.

Implements the maximum-effective-samples approach of Chodera,
J. Chem. Theory Comput. 12, 1799 (2016): choose the discard time t0 that
maximises the number of effectively independent samples in the remainder.

Read-only. Depends on numpy only. Python 3.10+.

Usage:
    equilibration_detect.py FILE --col 1 [--time-col 0] [--target 300]
                            [--delimiter ,] [--json]
    equilibration_detect.py FILE --list-columns

Lines starting with '#', '@' or '%' are treated as comments (GROMACS .xvg and
OpenMM StateDataReporter headers). Columns are 0-based.
"""
import argparse
import json
import sys

import numpy as np


def load(path, delimiter):
    rows = []
    header = None
    with open(path) as fh:
        for line in fh:
            s = line.strip()
            if not s:
                continue
            if s[0] in "#@%":
                header = s.lstrip("#@% ")
                continue
            parts = s.split(delimiter) if delimiter else s.split()
            try:
                rows.append([float(p) for p in parts])
            except ValueError:
                header = s  # non-numeric line, e.g. CSV header
    if not rows:
        raise SystemExit(f"error: no numeric rows found in {path}")
    width = {len(r) for r in rows}
    if len(width) != 1:
        raise SystemExit("error: rows have differing numbers of columns")
    return np.array(rows), header


def statistical_inefficiency(x):
    """g = 1 + 2 * sum (1 - t/N) C(t), truncated at first non-positive C(t)."""
    n = len(x)
    if n < 4:
        return 1.0
    d = x - x.mean()
    var = d.dot(d) / n
    if var == 0:
        return 1.0
    f = np.fft.rfft(d, 2 * n)
    acf = np.fft.irfft(f * np.conj(f))[:n] / (np.arange(n, 0, -1) * var)
    g = 1.0
    for t in range(1, n - 1):
        if acf[t] <= 0:
            break
        g += 2.0 * (1.0 - t / n) * acf[t]
    return max(g, 1.0)


def detect_equilibration(x, n_candidates=100):
    n = len(x)
    cands = np.unique(np.linspace(0, n - 4, min(n_candidates, n - 3)).astype(int))
    best_t0, best_neff, best_g = 0, -1.0, 1.0
    for t0 in cands:
        g = statistical_inefficiency(x[t0:])
        neff = (n - t0) / g
        if neff > best_neff:
            best_t0, best_neff, best_g = int(t0), neff, g
    return best_t0, best_g, best_neff


def drift_in_se(t, x, g):
    """Fitted linear change across the window, in units of its standard error."""
    n = len(x)
    if n < 4:
        return float("nan")
    tc = t - t.mean()
    slope = (tc @ (x - x.mean())) / (tc @ tc)
    resid = x - (x.mean() + slope * tc)
    n_eff = max(n / g, 3.0)
    se_slope = np.sqrt(resid.var(ddof=2) / (tc @ tc) * (n / n_eff))
    return float(abs(slope) / se_slope) if se_slope > 0 else float("nan")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("file")
    ap.add_argument("--col", type=int, help="0-based column of the series")
    ap.add_argument("--time-col", type=int, default=0)
    ap.add_argument("--delimiter", default=None, help="e.g. ',' for CSV; default whitespace")
    ap.add_argument("--target", type=float, help="target value (e.g. thermostat T)")
    ap.add_argument("--list-columns", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    data, header = load(a.file, a.delimiter)
    if a.list_columns:
        print(f"{data.shape[1]} columns, {data.shape[0]} rows")
        print(f"last header-like line: {header}")
        return
    if a.col is None:
        ap.error("--col is required unless --list-columns is used")
    if not (0 <= a.col < data.shape[1]) or not (0 <= a.time_col < data.shape[1]):
        ap.error(f"column index out of range (file has {data.shape[1]} columns)")

    t, x = data[:, a.time_col], data[:, a.col]
    if len(x) < 20:
        raise SystemExit("error: fewer than 20 points; result would be meaningless")
    if np.any(np.diff(t) < 0):
        print("warning: time decreases somewhere (restart or concatenation?)",
              file=sys.stderr)
    if not np.all(np.isfinite(x)):
        raise SystemExit("error: series contains NaN or inf (run may have blown up)")

    i0, g, neff = detect_equilibration(x)
    tail = x[i0:]
    mean = float(tail.mean())
    se = float(tail.std(ddof=1) * np.sqrt(g / len(tail)))
    out = {
        "n_points": int(len(x)),
        "t0_index": i0,
        "t0_time": float(t[i0]),
        "t0_fraction": float(i0 / len(x)),
        "statistical_inefficiency": float(g),
        "n_effective": float(neff),
        "mean_after_t0": mean,
        "std_error": se,
        "drift_in_se": drift_in_se(t[i0:], tail, g),
        # Drift over the whole series: persistent drift is trimmed away by t0
        # detection, so this is reported separately as extra evidence.
        "drift_full_series_in_se": drift_in_se(t, x, statistical_inefficiency(x)),
    }
    if a.target is not None:
        out["target"] = a.target
        out["offset_in_se"] = float(abs(mean - a.target) / se) if se > 0 else float("nan")

    if a.json:
        print(json.dumps(out, indent=2))
    else:
        for k, v in out.items():
            print(f"{k:26s} {v:.6g}" if isinstance(v, float) else f"{k:26s} {v}")


if __name__ == "__main__":
    main()
