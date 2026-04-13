"""
CSV Extractor Module

Handles extraction of data from CSV files.
"""

import glob
import logging
from pathlib import Path
from typing import List, Dict, Any

import pandas as pd


logger = logging.getLogger(__name__)


class CSVExtractor:
    """Extract data from CSV files."""
    
    def __init__(self, config: Dict[str, Any]):
        self.source_directory = Path(config.get('source_directory', 'data/raw'))
        self.file_pattern = config.get('file_pattern', '*.csv')
        self.encoding = config.get('encoding', 'utf-8')
        self.delimiter = config.get('delimiter', ',')
    
    def extract(self) -> pd.DataFrame:
        """
        Extract data from all matching CSV files.
        
        Returns:
            Combined DataFrame from all source files
        """
        pattern = str(self.source_directory / self.file_pattern)
        files = glob.glob(pattern)
        
        if not files:
            logger.warning(f"No files found matching pattern: {pattern}")
            return pd.DataFrame()
        
        logger.info(f"Found {len(files)} file(s) to process")
        
        dataframes = []
        for file_path in files:
            try:
                df = pd.read_csv(
                    file_path,
                    encoding=self.encoding,
                    delimiter=self.delimiter
                )
                logger.info(f"Extracted {len(df)} records from {file_path}")
                dataframes.append(df)
            except Exception as e:
                logger.error(f"Failed to extract {file_path}: {str(e)}")
                raise
        
        if dataframes:
            combined_df = pd.concat(dataframes, ignore_index=True)
            return combined_df
        
        return pd.DataFrame()
