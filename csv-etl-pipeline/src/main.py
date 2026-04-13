"""
CSV ETL Pipeline - Main Entry Point

Usage:
    python -m src.main
"""

import logging
from pathlib import Path

from src.extract.extractor import CSVExtractor
from src.transform.transformer import DataTransformer
from src.load.loader import DataLoader
from src.utils.config import load_config


def main():
    """Run the ETL pipeline."""
    # Load configuration
    config = load_config("config/settings.yaml")
    
    # Setup logging
    logging.basicConfig(
        level=getattr(logging, config['logging']['level']),
        format=config['logging']['format'],
        handlers=[
            logging.FileHandler(config['logging']['log_file']),
            logging.StreamHandler()
        ]
    )
    logger = logging.getLogger(__name__)
    
    try:
        logger.info("Starting ETL pipeline...")
        
        # Extract
        extractor = CSVExtractor(config['extract'])
        data = extractor.extract()
        logger.info(f"Extracted {len(data)} records")
        
        # Transform
        transformer = DataTransformer(config['transform'])
        transformed_data = transformer.transform(data)
        logger.info(f"Transformed {len(transformed_data)} records")
        
        # Load
        loader = DataLoader(config['load'])
        loader.load(transformed_data)
        logger.info("Data loaded successfully")
        
        logger.info("ETL pipeline completed successfully!")
        
    except Exception as e:
        logger.error(f"Pipeline failed: {str(e)}")
        raise


if __name__ == "__main__":
    main()
