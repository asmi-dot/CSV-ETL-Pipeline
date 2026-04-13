"""
Unit Tests for CSV ETL Pipeline
"""

import pytest
import pandas as pd
from pathlib import Path


class TestCSVExtractor:
    """Tests for the CSV Extractor module."""
    
    def test_extractor_initialization(self):
        """Test extractor initializes with default config."""
        from src.extract.extractor import CSVExtractor
        
        config = {
            'source_directory': 'data/raw',
            'file_pattern': '*.csv',
            'encoding': 'utf-8',
            'delimiter': ','
        }
        extractor = CSVExtractor(config)
        
        assert extractor.source_directory == Path('data/raw')
        assert extractor.file_pattern == '*.csv'
    
    def test_extract_empty_directory(self):
        """Test extraction from empty directory returns empty DataFrame."""
        from src.extract.extractor import CSVExtractor
        
        config = {
            'source_directory': 'data/raw',
            'file_pattern': '*.csv',
            'encoding': 'utf-8',
            'delimiter': ','
        }
        extractor = CSVExtractor(config)
        result = extractor.extract()
        
        assert isinstance(result, pd.DataFrame)


class TestDataTransformer:
    """Tests for the Data Transformer module."""
    
    def test_transformer_initialization(self):
        """Test transformer initializes with default config."""
        from src.transform.transformer import DataTransformer
        
        config = {
            'drop_duplicates': True,
            'handle_missing': 'drop',
            'columns_to_keep': []
        }
        transformer = DataTransformer(config)
        
        assert transformer.drop_duplicates is True
        assert transformer.handle_missing == 'drop'
    
    def test_transform_drop_duplicates(self):
        """Test dropping duplicate rows."""
        from src.transform.transformer import DataTransformer
        
        config = {'drop_duplicates': True, 'handle_missing': 'ignore', 'columns_to_keep': []}
        transformer = DataTransformer(config)
        
        df = pd.DataFrame({'col1': [1, 1, 2], 'col2': ['a', 'a', 'b']})
        result = transformer.transform(df)
        
        assert len(result) == 2
    
    def test_transform_empty_dataframe(self):
        """Test transformation of empty DataFrame."""
        from src.transform.transformer import DataTransformer
        
        config = {'drop_duplicates': True, 'handle_missing': 'drop', 'columns_to_keep': []}
        transformer = DataTransformer(config)
        
        df = pd.DataFrame()
        result = transformer.transform(df)
        
        assert result.empty


class TestDataLoader:
    """Tests for the Data Loader module."""
    
    def test_loader_initialization(self):
        """Test loader initializes with default config."""
        from src.load.loader import DataLoader
        
        config = {
            'output_directory': 'data/output',
            'output_format': 'csv',
            'include_timestamp': True
        }
        loader = DataLoader(config)
        
        assert loader.output_format == 'csv'
