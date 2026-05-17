"""
Simple tests for the analysis
"""

import pytest
import pandas as pd
import os

def test_data_exists():
    """Test if data file exists"""
    assert os.path.exists('data/sales_data (1).csv'), "Data file not found!"

def test_data_loads():
    """Test if data loads correctly"""
    df = pd.read_csv('data/sales_data (1).csv')
    assert len(df) > 0, "Data is empty!"
    assert 'Total_Sales' in df.columns, "Missing Total_Sales column!"

def test_calculations():
    """Test if calculations work"""
    df = pd.read_csv('data/sales_data (1).csv')
    total = df['Total_Sales'].sum()
    assert total > 0, "Total sales should be positive!"

def test_visualizations_exist():
    """Test if visualizations were created"""
    # Run main first
    os.system('python main.py')
    
    assert os.path.exists('visualizations/bar_chart.png'), "Bar chart not created!"
    assert os.path.exists('visualizations/pie_chart.png'), "Pie chart not created!"
    assert os.path.exists('visualizations/line_chart.png'), "Line chart not created!"

if __name__ == "__main__":
    pytest.main([__file__, '-v'])