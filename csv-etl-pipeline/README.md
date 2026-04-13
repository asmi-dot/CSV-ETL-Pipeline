# CSV ETL Pipeline

A modular Extract, Transform, Load (ETL) pipeline for processing CSV files.

## Folder Structure

```
csv-etl-pipeline/
├── data/
│   ├── raw/          # Source CSV files (input)
│   ├── processed/    # Intermediate processed files
│   └── output/       # Final output files
├── logs/             # Application logs
├── config/           # Configuration files (YAML, JSON, .env)
├── src/
│   ├── extract/      # Data extraction logic
│   ├── transform/    # Data transformation logic
│   ├── load/         # Data loading logic
│   └── utils/        # Utility functions and helpers
├── tests/            # Unit and integration tests
├── scripts/          # Shell scripts and automation
└── docs/             # Documentation
```

## Quick Start

1. Place input CSV files in `data/raw/`
2. Configure settings in `config/`
3. Run the pipeline: `python -m src.main`
4. Check output in `data/output/`

## Requirements

- Python 3.8+
- See `requirements.txt` for dependencies
