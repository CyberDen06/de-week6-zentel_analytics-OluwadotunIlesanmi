import pandas as pd
import numpy as np
from datetime import datetime

def service_data(path):
    try:
        tables = {}
        # Load main service data
        tables['service_data'] = pd.read_csv(f"{path}/service_data.csv") 

        # Load Lookup tables
        tables['employee'] = pd.read_csv(f"{path}/employee.csv")
        tables['channel_type'] = pd.read_csv(f"{path}/channel_type.csv")
        tables['service_type'] = pd.read_csv(f"{path}/service_type.csv")
        tables['fault_type'] = pd.read_csv(f"{path}/fault_type.csv")
        tables['location'] = pd.read_csv(f"{path}/location.csv")

        print("Loading Successful")
        return tables
    
    except FileNotFoundError as e: 
        print(f"error loading files: {e}")
        raise

def clean_service_time(service_type_df):
    service_time = service_type_df.copy()

    print("Started data cleaning") 

    # convert timestamp columns to datetime
    time_columns = ['Ticket Open Time', 'Ticket Resp Time', 'Issue Res Time', 'Ticket Close Time']
    for col in time_columns:
        service_time[col] = pd.to_datetime(service_time[col], errors = 'coerce')
        print(f"Converted {col} to datetime")

    
    service_time['Operator'] = service_time['Operator'].fillna('Unknown')
    service_time['Fault Type'] = service_time['Fault Type'].fillna('Unknown')

    print(f"Missing values in 'Operator' and 'Fault Type' cleaned successfully")
    print(service_time.head())
    
    return service_time

def tickets_enricher(service_time_df, employee_df, channel_type_df, service_type_df, fault_type_df, location_df):
    df = service_time_df.copy()

    print("Enriching data with lookup tables")
    # Join with channel data
    df = pd.merge(df, channel_type_df, left_on='Report Channel', right_on='Channel Key', how= 'left')
    # Join with employee data
    df= pd.merge(df, employee_df, left_on='Operator', right_on='Employee_Name', how='left' )
    
    # Extract service code and Join it with  service type
    df['Service_Code'] = df['Report ID'].str.extract(r'([A-Z]+)$')
    df= pd.merge(df, service_type_df, left_on='Service_Code', right_on='Service Code', how='left')
    # Join with fault type
    df= pd.merge(df, fault_type_df, left_on='Fault Type', right_on='Fault', how= 'left')
    # Join with location
    df = pd.merge(df, location_df, left_on='State Key', how='left')

    print("Data enrichment completed")
    print(df.head())

    return df

def calculate_sla_metrics(df):
    # Calculate the SLA metric with the enriched df data

    df_sla = df.copy()      # Create a copy of the Enriched Dataframe for sla calc
    print("Calculating SLA metrics")

    # Calculate Response SLA in seconds
    df_sla['Response_seconds'] = (df_sla['Ticket Resp Time'] - df_sla['Ticket Open Time']).dt.total_seconds()

    # Calculate Resolution SLA in minutes
    df_sla['Resolution_mins'] = df_sla(['Issue Res Time'] - df_sla['Ticket Resp Time']).dt.total_seconds() / 60

    # SLA Compliance checks
    df_sla['Response_SLA_Pass'] = df_sla['Response_seconds'] <= 10
    df_sla['Resolution_SLA_pass'] = df_sla['Resolution_mins'] <= 180

    # Resolution Categorization
    conditions = [
        df_sla['Resolution_mins'] < 30, 
        (df_sla['Resolution_mins'] >= 30) & (df_sla['Resolution_mins'] < 60), 
        (df_sla['Resolution_mins'] >= 60) & (df_sla['Resolution_mins'] < 180), 
        df_sla['Response_mins'] > 180 
    ]
    # Choices to choose from based on Resolution categorization
    choices = ['Excellent', 'Good', 'Fair', 'Critical']
    df_sla ['Resolution_category'] = np.select(conditions, choices, default='Unknown')

    # Escalation
    df_sla['Needs_escalation'] = df_sla['Resolution_mins'] > 180

    print("SLA metrics calculated")

    return df_sla







    ]








 
