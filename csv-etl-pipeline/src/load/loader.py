"""
Data Loader Module

Handles loading transformed data to output destinations.
"""

import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, Any

import pandas as pd


logger = logging.getLogger(__name__)


class DataLoader:
    """Load transformed data to output destination."""
    
    def __init__(self, config: Dict[str, Any]):
        self.output_directory = Path(config.get('output_directory', 'data/output'))
        self.output_format = config.get('output_format', 'csv')
        self.include_timestamp = config.get('include_timestamp', True)
        
        # Ensure output directory exists
        self.output_directory.mkdir(parents=True, exist_ok=True)
    
    def load(self, df: pd.DataFrame) -> str:
        """
        Load DataFrame to output destination.
        
        Args:
            df: DataFrame to save
            
        Returns:
            Path to the saved file
        """
        if df.empty:
            logger.warning("Empty DataFrame received for loading")
            return ""
        
        # Generate output filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        base_name = f"output_{timestamp}" if self.include_timestamp else "output"
        
        output_path = self.output_directory / f"{base_name}.{self.output_format}"
        
        logger.info(f"Saving {len(df)} records to {output_path}")
        
        try:
            if self.output_format == 'csv':
                df.to_csv(output_path, index=False)
            elif self.output_format == 'json':
                df.to_json(output_path, orient='records', indent=2)
            elif self.output_format == 'parquet':
                df.to_parquet(output_path, index=False)
            else:
                raise ValueError(f"Unsupported output format: {self.output_format}")
            
            logger.info(f"Successfully saved data to {output_path}")
            return str(output_path)
            
        except Exception as e:
            logger.error(f"Failed to save data: {str(e)}")
            raise
