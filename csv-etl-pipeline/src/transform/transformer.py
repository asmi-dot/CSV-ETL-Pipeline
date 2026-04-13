"""
Data Transformer Module

Handles data transformation operations.
"""

import logging
from typing import Dict, Any, Optional

import pandas as pd


logger = logging.getLogger(__name__)


class DataTransformer:
    """Transform extracted data."""
    
    def __init__(self, config: Dict[str, Any]):
        self.drop_duplicates = config.get('drop_duplicates', True)
        self.handle_missing = config.get('handle_missing', 'drop')
        self.columns_to_keep = config.get('columns_to_keep', [])
    
    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Apply transformations to the DataFrame.
        
        Args:
            df: Input DataFrame
            
        Returns:
            Transformed DataFrame
        """
        if df.empty:
            logger.warning("Empty DataFrame received for transformation")
            return df
        
        logger.info(f"Starting transformation on {len(df)} records")
        
        # Drop duplicates if configured
        if self.drop_duplicates:
            initial_count = len(df)
            df = df.drop_duplicates()
            logger.info(f"Dropped {initial_count - len(df)} duplicate records")
        
        # Handle missing values
        if self.handle_missing == 'drop':
            df = df.dropna()
            logger.info("Dropped rows with missing values")
        elif self.handle_missing == 'fill':
            df = df.fillna(0)
            logger.info("Filled missing values with 0")
        
        # Keep only specified columns if configured
        if self.columns_to_keep:
            df = df[self.columns_to_keep]
            logger.info(f"Kept only specified columns: {self.columns_to_keep}")
        
        logger.info(f"Transformation complete. {len(df)} records remaining")
        return df
