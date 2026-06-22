# Clinical VCF Validator

A small Python CLI tool to validate clinical genomic VCF files.



## Features

- Parse VCF files
- Count genomic variants
- Detect missing quality scores

---

## Installation

```bash
git clone https://github.com/yourname/clinical-vcf-validator
cd clinical-vcf-validator

python -m venv .venv
source .venv/bin/activate

pip install -e .
```

## Run

```bash
 python -m src.cli sample.vcf
```

## Run tests
```bash
pytest
```