#!/usr/bin/env python3
"""Extract setup-checklist-relevant settings from a GROMACS .mdp or AMBER mdin.

Read-only; standard library only; Python 3.10+. Prints normalised settings
and objective flags. It does not apply defaults: a missing parameter is
reported as "not set", and the caller must check the engine documentation.

Usage:
    extract_settings.py FILE [--engine gromacs|amber] [--json]

The engine is guessed from the extension (.mdp -> gromacs) or content
('&cntrl' -> amber) if not given.
"""
import argparse
import json
import re
import sys

GROMACS_KEYS = [
    "integrator", "dt", "nsteps", "constraints", "constraint-algorithm",
    "tcoupl", "tc-grps", "tau-t", "ref-t",
    "pcoupl", "pcoupltype", "tau-p", "ref-p", "compressibility",
    "coulombtype", "rcoulomb", "vdwtype", "vdw-modifier", "rvdw", "dispcorr",
    "cutoff-scheme", "pbc", "define", "gen-vel", "continuation",
    "nstenergy", "nstxout-compressed",
]
AMBER_KEYS = [
    "imin", "nstlim", "dt", "ntc", "ntf", "ntt", "temp0", "gamma_ln",
    "ntp", "barostat", "pres0", "taup", "cut", "ntb", "ntr",
    "irest", "ntx", "ntpr", "ntwx", "ntwr", "iwrap", "ig",
]


def parse_gromacs(text):
    out = {}
    for line in text.splitlines():
        line = line.split(";", 1)[0].strip()
        if "=" not in line:
            continue
        k, v = line.split("=", 1)
        out[k.strip().lower().replace("_", "-")] = v.strip()
    return out


def parse_amber(text):
    m = re.search(r"&cntrl(.*?)(?:&end|^\s*/)", text, re.S | re.I | re.M)
    if not m:
        raise SystemExit("error: no &cntrl namelist found")
    body = re.sub(r"!.*", "", m.group(1))
    out = {}
    for k, v in re.findall(r"(\w+)\s*=\s*([^,\s]+)", body):
        out[k.lower()] = v
    return out


def num(s):
    try:
        return float(str(s).split()[0])
    except (ValueError, IndexError):
        return None


def flags_gromacs(s):
    f = []
    for key, label in (("tcoupl", "thermostat"), ("pcoupl", "barostat")):
        if s.get(key, "").lower() == "berendsen":
            f.append(f"{key} = berendsen: weak-coupling {label} does not give the "
                     "correct fluctuation distribution; acceptable for early "
                     "equilibration, questionable for production")
    if s.get("integrator", "").lower() in ("md", "md-vv") and "tcoupl" not in s:
        f.append("tcoupl not set: check engine default for the installed version")
    if "define" in s and "posres" in s["define"].lower():
        f.append(f"define = {s['define']}: position restraints active")
    if s.get("pcoupl", "no").lower() != "no" and "pcoupl" in s and "tcoupl" not in s:
        f.append("barostat set without thermostat setting in file")
    ct = s.get("coulombtype", "").lower()
    if ct in ("cut-off", "cutoff"):
        f.append("coulombtype = cut-off: plain truncation of electrostatics; the "
                 "checklist expects either a cutoff larger than the system or "
                 "periodic long-range treatment (PME)")
    rc, rv = num(s.get("rcoulomb")), num(s.get("rvdw"))
    if rc is not None and rv is not None and abs(rc - rv) > 1e-9 and ct.startswith("pme"):
        f.append(f"rcoulomb ({rc}) != rvdw ({rv}): allowed with PME, but confirm "
                 "this was intended and matches the force field's validation")
    for k, name in (("rvdw", "rvdw"), ("rcoulomb", "rcoulomb")):
        v = num(s.get(k))
        if v is not None and v < 0.8:
            f.append(f"{name} = {v} nm is short; confirm it matches the force "
                     "field's intended settings")
    if "dispcorr" not in s:
        f.append("DispCorr not set in file: check the engine default and whether "
                 "the force field expects a dispersion correction")
    return f


def flags_amber(s):
    f = []
    if s.get("ntt") == "1":
        f.append("ntt = 1: Berendsen-type weak-coupling thermostat does not give "
                 "the correct temperature distribution")
    if num(s.get("ntp")) and num(s.get("ntp")) > 0:
        if s.get("barostat") == "1":
            f.append("barostat = 1: Berendsen barostat does not give the correct "
                     "pressure distribution")
        elif "barostat" not in s:
            f.append("ntp > 0 and barostat not set: check the default barostat for "
                     "the installed version (may be Berendsen)")
    if s.get("ntr") == "1":
        f.append("ntr = 1: positional restraints active")
    if s.get("ntb") == "0":
        f.append("ntb = 0: non-periodic; check the cutoff vs. system size as the "
                 "checklist requires for finite systems")
    if s.get("irest") == "0":
        f.append("irest = 0: new run (velocities not read); expected only for a "
                 "fresh start")
    if s.get("ntc") in (None, "1") and num(s.get("dt")) and num(s.get("dt")) > 0.0015:
        f.append(f"dt = {s.get('dt')} ps without bond constraints (ntc not set to "
                 "2 or 3): check stability and energy conservation")
    return f


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("file")
    ap.add_argument("--engine", choices=["gromacs", "amber"])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    try:
        text = open(a.file).read()
    except OSError as e:
        raise SystemExit(f"error: {e}")
    engine = a.engine or ("gromacs" if a.file.endswith(".mdp")
                          else "amber" if re.search(r"&cntrl", text, re.I) else None)
    if engine is None:
        raise SystemExit("error: cannot tell the engine; pass --engine")

    if engine == "gromacs":
        s, keys, flags = parse_gromacs(text), GROMACS_KEYS, flags_gromacs
    else:
        s, keys, flags = parse_amber(text), AMBER_KEYS, flags_amber
    s = {k: v for k, v in s.items()}
    rel = {k: s.get(k, None) for k in keys}
    fl = flags(s)
    if a.json:
        print(json.dumps({"engine": engine, "settings": rel, "flags": fl}, indent=2))
        return
    print(f"engine: {engine}")
    for k, v in rel.items():
        print(f"  {k:22s} {v if v is not None else '(not set in file)'}")
    print("flags (informational, not verdicts):" if fl else "no flags raised")
    for x in fl:
        print(f"  - {x}")


if __name__ == "__main__":
    main()
