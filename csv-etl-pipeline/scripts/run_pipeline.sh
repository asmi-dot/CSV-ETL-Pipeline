#!/bin/bash

# CSV ETL Pipeline Runner Script

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

cd "$PROJECT_DIR"

echo "=== CSV ETL Pipeline ==="
echo "Project directory: $PROJECT_DIR"
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt --quiet

# Run the pipeline
echo "Running ETL pipeline..."
python -m src.main

echo ""
echo "=== Pipeline Complete ==="
