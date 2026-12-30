# GRC Control Mapping — ISO 27001 ↔ NIST CSF 2.0 ↔ DORA

[![CI](https://github.com/GarciaVillenaLuis/grc-control-mapping/actions/workflows/ci.yml/badge.svg)](https://github.com/GarciaVillenaLuis/grc-control-mapping/actions/workflows/ci.yml) [![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)

> One control, three frameworks: where your ISO 27001 evidence already answers DORA, and where it does not.

A versioned mapping between **ISO/IEC 27001:2022 Annex A controls**,
**NIST Cybersecurity Framework 2.0** categories and **DORA** (Regulation (EU)
2022/2554) articles, as CSV and JSON, with a small coverage script.

Built from GRC practice: most organisations I see already run ISO 27001 and
now have to evidence DORA, while boards ask for NIST CSF language. This mapping
makes the overlaps — and the genuine gaps — explicit and reviewable in a pull
request, instead of living in a spreadsheet nobody can diff.

## Quick start

```bash
git clone https://github.com/GarciaVillenaLuis/grc-control-mapping.git
cd grc-control-mapping
python3 coverage.py
python3 coverage.py --format json
head data/mapping.csv
```

## How it works

- `data/mapping.csv` / `data/mapping.json` — the mapping itself, one row per
  ISO 27001 control, with the corresponding NIST CSF 2.0 categories and DORA
  article areas.
- `coverage.py` — standard-library summary of mapping coverage per framework.
- `examples/` — a synthetic worked example of reading the mapping for a
  fictional insurer. Tests validate the data on every push.

## Limitations — read before relying on it

- A curated starting point (14 controls), **not** a complete or authoritative
  crosswalk: mappings are interpretive, and your competent authority, auditor
  and legal counsel have the final word.
- DORA references are to article areas, not a substitute for the regulatory
  text, RTS/ITS or EBA guidance.
- No client or employer material: public frameworks and synthetic examples only.

## Author

**Luis García Villena** — Security Transformation Analyst at Accenture, focused on
cybersecurity GRC and transformation (ISO 27001, NIST CSF 2.0, DORA, IAM,
third-party risk and cloud security). [LinkedIn](https://www.linkedin.com/in/luis-garcia-villena/)

Personal project, built and maintained outside work. No client or employer material.
Licensed under the [Apache License 2.0](LICENSE).
