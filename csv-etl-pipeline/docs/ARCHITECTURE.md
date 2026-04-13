# CSV ETL Pipeline Architecture

## Overview

This project implements a modular Extract, Transform, Load (ETL) pipeline for processing CSV files.

## Components

### 1. Extract (`src/extract/`)
- **CSVExtractor**: Reads CSV files from the `data/raw/` directory
- Supports configurable delimiters, encodings, and file patterns
- Combines multiple source files into a single DataFrame

### 2. Transform (`src/transform/`)
- **DataTransformer**: Applies data cleaning and transformation rules
- Features:
  - Duplicate removal
  - Missing value handling (drop/fill)
  - Column selection

### 3. Load (`src/load/`)
- **DataLoader**: Writes processed data to output formats
- Supported formats: CSV, JSON, Parquet
- Automatic timestamped filenames

### 4. Utilities (`src/utils/`)
- Configuration loading from YAML files
- Shared helper functions

## Data Flow

```
data/raw/*.csv → [Extractor] → DataFrame → [Transformer] → Clean Data → [Loader] → data/output/
```

## Configuration

All settings are managed in `config/settings.yaml`:
- Source directory and file patterns
- Transformation rules
- Output format and location
- Logging configuration

## Extending the Pipeline

To add new functionality:

1. **New Extractor**: Create a class in `src/extract/` implementing the `extract()` method
2. **New Transformer**: Add transformation methods in `src/transform/`
3. **New Loader**: Implement a loader in `src/load/` supporting additional output formats
