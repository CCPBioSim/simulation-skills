#!/usr/bin/env python3
"""Tests for extract_settings.py using small hand-written inputs.

Run: python3 test_extract.py
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "extract_settings.py"


def run(path, *extra, check=True):
    return subprocess.run([sys.executable, str(SCRIPT), str(path), *extra],
                          capture_output=True, text=True, check=check)


GOOD_MDP = """
; production
integrator = md
dt = 0.002
nsteps = 5000000
constraints = h-bonds
tcoupl = v-rescale
tc_grps = System
tau_t = 0.1
ref_t = 300
pcoupl = c-rescale
tau_p = 2.0
ref_p = 1.0
compressibility = 4.5e-5
coulombtype = PME
rcoulomb = 1.0
rvdw = 1.0
DispCorr = EnerPres
"""
BAD_MDP = """
integrator = md
dt = 0.002
tcoupl = Berendsen
pcoupl = Berendsen
coulombtype = cut-off
rcoulomb = 0.9
rvdw = 0.9
define = -DPOSRES
"""
BAD_MDIN = """production
 &cntrl
  imin=0, irest=1, ntx=5,
  nstlim=500000, dt=0.002,
  ntc=2, ntf=2, ntb=2, ntp=1, taup=2.0,
  ntt=1, temp0=300.0, cut=9.0,
 /
"""
GOOD_MDIN = """production
 &cntrl
  imin=0, irest=1, ntx=5, nstlim=500000, dt=0.002, ntc=2, ntf=2,
  ntb=2, ntp=1, barostat=2, ntt=3, gamma_ln=1.0, temp0=300.0, cut=9.0,
 &end
"""

with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    (d / "good.mdp").write_text(GOOD_MDP)
    (d / "bad.mdp").write_text(BAD_MDP)
    (d / "bad.in").write_text(BAD_MDIN)
    (d / "good.in").write_text(GOOD_MDIN)

    r = json.loads(run(d / "good.mdp", "--json").stdout)
    assert r["settings"]["tcoupl"] == "v-rescale"
    assert r["settings"]["tc-grps"] == "System", "underscores should normalise"
    assert r["settings"]["dispcorr"] == "EnerPres", "key case should normalise"
    assert r["flags"] == [], r["flags"]

    r = json.loads(run(d / "bad.mdp", "--json").stdout)
    text = " ".join(r["flags"])
    assert "berendsen" in text.lower() and "cut-off" in text
    assert "position restraints" in text and "DispCorr" in text
    assert r["settings"]["rvdw"] == "0.9"
    assert r["settings"]["tau-p"] is None, "missing keys reported as None, not defaulted"

    r = json.loads(run(d / "bad.in", "--json").stdout)
    text = " ".join(r["flags"])
    assert r["engine"] == "amber" and r["settings"]["cut"] == "9.0"
    assert "ntt = 1" in text and "barostat not set" in text

    r = json.loads(run(d / "good.in", "--json").stdout)
    assert r["flags"] == [], r["flags"]

    (d / "mystery.txt").write_text("hello")
    p = run(d / "mystery.txt", check=False)
    assert p.returncode != 0 and "engine" in p.stderr
    p = run(d / "missing.mdp", check=False)
    assert p.returncode != 0
print("all tests passed")
