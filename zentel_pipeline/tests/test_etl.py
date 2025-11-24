""" Tests for ETL functions """

import pandas as pd
import pytest
from datetime import datetime
from pipeline.etl import clean_service_time, tickets_enricher

def test_clean_service_time():
    # Data with missing values and incorrect datetime formats
    test_data = pd.DataFrame({
        'Ticket Open Time ': ['2025-11-15 10:00:00'],
        'Ticket Resp Time': ['2025-11-15 10:10:00'],
        'Issue Res Time': ['2025-11-16 02:00:00'],  
        'Ticket Close Time': ['2025-11-15 02:30:00  '],
        'Operator': [None],                 
        'Fault Type': [None]           
    })

    cleaned_data = clean_service_time(test_data)

    # Test Datetime Conversion
    assert pd.to_datetime(cleaned_data['Ticket Open Time']).dtype == 'datetime64[ns]' 
    assert pd.to_datetime(cleaned_data['Ticket Resp Time']).dtype == 'datetime64[ns]'
    assert pd.to_datetime(cleaned_data['Issue Res Time']).dtype == 'datetime64[ns]'
    assert pd.to_datetime(cleaned_data['Ticket Close Time']).dtype == 'datetime64[ns]'

    # Test missing value handling
    assert cleaned_data['Operator'].iloc[0] == 'Unknown'  
    assert cleaned_data['Fault Type'].iloc[0] == 'Unknown'    

def test_tickets_enricher():
    tickets_data = pd.DataFrame({
        'Report ID': ['RPT1001A'],
        'Report Channel': ['CH001'],
        'Operator': ['Kola'],
        'Fault Type': ['Network Issue'],
        'State Key': ['ST001']      
    })

    cleaned_tickets = tickets_enricher(tickets_data)
    # Test if enrichment columns are added
    assert 'Channel Key' in cleaned_tickets.columns     
    assert 'Employee_Name' in cleaned_tickets.columns   
    assert 'Service Code' in cleaned_tickets.columns    
    assert 'Fault' in cleaned_tickets.columns   
    assert 'State Key' in cleaned_tickets.columns   
    assert 'Service_Code' in cleaned_tickets.columns    
    assert cleaned_tickets['Service_Code'].iloc[0] == 'A'   
    assert cleaned_tickets['Employee_Name'].iloc[0] == 'Kola'   
    assert cleaned_tickets['Channel Key'].iloc[0] == 'CH001' 
    assert cleaned_tickets['Fault'].iloc[0] == 'Network Issue'  
    assert cleaned_tickets['State Key'].iloc[0] == 'ST001'  
    

