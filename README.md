# ipt2-gradecalc

[![CI](https://github.com/Cheska05-eng/ipt2-gradecalc/actions/workflows/ci.yml/badge.svg)](https://github.com/Cheska05-eng/ipt2-gradecalc/actions/workflows/ci.yml)

A small grade calculator for IT 316 – Integrative Programming and Technologies 2.
It computes a final grade (30% prelim, 30% midterm, 40% finals) and a PASSED/FAILED remark.

<!-- Activity 3: paste your CI status badge on the next line -->


## Team

Team description: Our team aims to create a simple and reliable Python Grade Calculator for the IPT2 project.

| Role      |         Name           | GitHub username |
|-----------|------------------------|-----------------|
| Partner A |Francheska Beatriz      | Cheska05-eng    |
| Partner B |Jheralden Mulaan        | Not applicable  |

## How to run the tests

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -v --cov=grades --cov-report=term-missing
```
