#!/usr/bin/env python3
"""Synthetic tests for equilibration_detect.py (no real MD data needed).

Run: python3 test_synthetic.py
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "equilibration_detect.py"
rng = np.random.default_rng(0)


def ar1(n, phi=0.9, sigma=1.0):
    x = np.zeros(n)
    for i in range(1, n):
        x[i] = phi * x[i - 1] + rng.normal(0, sigma)
    return x


def run(path, *extra):
    out = subprocess.run([sys.executable, str(SCRIPT), str(path), "--json", *extra],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def write_xvg(path, t, x):
    with open(path, "w") as f:
        f.write('# generated\n@ title "test"\n')
        for a, b in zip(t, x):
            f.write(f"{a:.3f} {b:.6f}\n")


with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    n = 5000
    t = np.arange(n) * 0.2  # ps

    # 1. Exponential transient (relaxation time 250 points) then stationary noise
    x = 300 + 20 * np.exp(-np.arange(n) / 250) + ar1(n)
    write_xvg(d / "transient.xvg", t, x)
    r = run(d / "transient.xvg", "--col", "1", "--target", "300")
    print("transient:", {k: round(v, 3) for k, v in r.items() if isinstance(v, float)})
    assert 100 < r["t0_index"] < 1500, "t0 should land after the transient"
    assert r["t0_fraction"] < 0.5
    assert abs(r["mean_after_t0"] - 300) < 1.0
    assert r["drift_in_se"] < 3

    # 2. Already stationary: t0 should be small
    write_xvg(d / "flat.xvg", t, 300 + ar1(n))
    r = run(d / "flat.xvg", "--col", "1")
    print("flat:", {k: round(v, 3) for k, v in r.items() if isinstance(v, float)})
    assert r["t0_fraction"] < 0.3

    # 3. Persistent linear drift: drift statistic must be large
    write_xvg(d / "drift.xvg", t, 300 + 0.004 * np.arange(n) + ar1(n))
    r = run(d / "drift.xvg", "--col", "1")
    print("drift:", {k: round(v, 3) for k, v in r.items() if isinstance(v, float)})
    # Detection trims a persistent drift (large t0), so it is caught by the
    # t0 fraction and by the full-series drift statistic, not the post-t0 one.
    assert r["t0_fraction"] > 0.5, "persistent drift should force a late t0"
    assert r["drift_full_series_in_se"] > 3, "linear drift should be flagged"

    # 4. CSV with commented OpenMM-style header
    with open(d / "state.csv", "w") as f:
        f.write('#"Step","Temperature (K)"\n')
        for i, v in enumerate(300 + ar1(2000)):
            f.write(f"{i * 500},{v:.5f}\n")
    r = run(d / "state.csv", "--col", "1", "--delimiter", ",")
    assert r["n_points"] == 2000

    # 5. NaN input must fail loudly, not pass silently
    bad = 300 + ar1(100)
    bad[50] = np.nan
    write_xvg(d / "nan.xvg", np.arange(100), bad)
    p = subprocess.run([sys.executable, str(SCRIPT), str(d / "nan.xvg"), "--col", "1"],
                       capture_output=True, text=True)
    assert p.returncode != 0 and "NaN" in p.stderr
print("all tests passed")
