#!/usr/bin/env python3
"""Verify XRfolio pack completeness: 4 projects, links, disclosures, word counts."""
import pathlib, re, sys
root = pathlib.Path(__file__).parent
pack = (root / "PORTFOLIO-PACK.md").read_text()
entry = (root / "ENTRY-FORM.md").read_text()
html = (root / "index.html").read_text()
projects = ["vrm-forge", "runwaylab-simulator", "qnx-deadline-lens", "codesteps-debug-lab"]
fails = []
for p in projects:
    if f"https://github.com/wzdmn/{p}" not in pack: fails.append(f"pack missing link {p}")
    if f"https://github.com/wzdmn/{p}" not in html: fails.append(f"preview missing link {p}")
for label in ["FLIGHT 01", "FLIGHT 02", "FLIGHT 03", "FLIGHT 04"]:
    if label not in pack: fails.append(f"pack missing {label}")
n_disc = pack.count("**AI disclosure:**")
if n_disc != 4: fails.append(f"AI disclosures in pack: {n_disc} != 4")
if html.count("AI disclosure:") != 4: fails.append("preview disclosures != 4")
for needle in ["Dec 21, 2026 17:59", "China", "18+", "unchanged after the deadline"]:
    if needle not in entry: fails.append(f"entry form missing: {needle}")
for section in ["Problem:", "My role:", "Process:", "Result:"]:
    if pack.count(section) < 4: fails.append(f"pack section {section} <4")
# word counts per write-up
parts = re.split(r"### FLIGHT 0\d", pack)[1:5]
counts = [len(p.split()) for p in parts]
for i, c in enumerate(counts, 1):
    print(f"Flight 0{i} write-up words: {c}")
    if not (60 <= c <= 220): fails.append(f"Flight 0{i} word count {c} out of 60-220")
print(f"Pack words: {len(pack.split())}, Entry words: {len(entry.split())}")
if fails:
    print("FAIL:"); [print(" -", f) for f in fails]; sys.exit(1)
print("PASS: 4 projects, 4 links (pack+preview), 4 AI disclosures, deadline/eligibility present")
