import pandas as pd
import json
from datetime import datetime

# Analysis functions for generating insights and reports

def generate_weekly_kpis(df):

    print(" Generating weekly KPIs")

    df_weekly = df.copy()
    df_weekly['week'] = df_weekly['Ticket Open Time'].dt.isocalendar().week

    df_weekly['year'] = df_weekly['Ticket Open Time'].dt.year

    # Group by week and calculate KPIs
    weekly_kpis = df_weekly.groupby(['year', 'week']).agg({
        'Report ID': 'count',
        'response_sla_pass': 'mean',
        'resolution_sla_pass': 'mean', 
        'response_seconds': 'mean',
        'resolution_mins': 'mean'
    }).reset_index()

    # Rename analyzed columns
    df_weekly.columns = ['year', 'week', 'total_tickets', 'response_sla_rate', 'resolution_sla_rate', 'avg_response_secs', 'avg_resolution_mins']

    # Format rates as percentages
    weekly_kpis['response_sla_rate'] = weekly_kpis['response_sla_rate'] * 100
    weekly_kpis['resolution_sla_rate'] = weekly_kpis['resolution_sla_rate'] * 100

    # Save KPI reports to CSV
    weekly_kpis.to_csv('reports/weekly_kpis.csv', index=False)
    print("Weekly Kpis saved to 'reports/weekly_kpis.csv'")

    return weekly_kpis

# Method to generate manager and operator performance report
def generate_performance_report(df): 

    print("Generating performance report")

    # Managr performance
    manager_performance = df.groupby['Manager'].agg({
        'Report ID': 'count',
        'response_sla_pass': 'mean', 
        'resolution_sla_pass': 'mean', 
        'response_seconds': 'mean', 
        'resolution_mins': 'mean'
    }).reset_index()

    # Operator Performance
    operator_performance= df.groupby(['Manager', 'Employee_Name']).agg({
        'Report ID': 'count',
        'response_sla_pass': 'mean',
        'resolution_sla_pass': 'mean',
        'response_seconds': 'mean',
        'response_mins': 'mean',
    }).reset_index()

    # Rank Manager's performance
    manager_performance['response_rank'] = manager_performance['response_sla_pass'].rank(ascending=False)
    manager_performance['resolution_rank'] = manager_performance['resolution_sla_pass'].rank(ascending=False)
    
    # Rank Operator's performance
    operator_performance['response_rank'] = operator_performance.groupby('Manager')['response_sla_pass'].rank(ascending=False)
    operator_performance['resolution_rank'] = operator_performance.groupby('Manager')['resolution_sla_pass'].rank(ascending=False)

    # Create performance report
    performance_report = {
        'summary': {
            'total_tickets': len(df), 
            'overall_response_sla_rate': df['response_sla_pass'].mean() * 100, 
            'overall_resolution_sla_rate': df['resolution_sla_pass'].mean() * 100, 
            'generated_at': datetime.now().isoformat()
        },
        'top_managers': manager_performance.nlargest(5, 'resolution_sla_pass').to_dict('records'), 
        'bottom_managers': manager_performance.nsmallest(5, 'resolution_sla_pass').to_dict('records'), 
        'manager_performance': manager_performance.to_dict('records'),
        'operator_performance': manager_performance.to_dict('records')
    }
    # Save report to a JSON file
    with open('reports/manager_operator_performance_report.json', 'w') as f:
        json.dump(performance_report, f, indent=2)

    return performance_report

    print("Performance report saved to 'reports/manager_operator_performance_report.json'") 
    return performance_report

def generate_escalations(df):
    print("Generating escalations report")

    # Filter tickets that breached SLA
    escalated_tickets = df[(df['response_sla_pass'] == False) | (df['resolution_sla_pass'] == False)]

    # Save escalations to CSV
    escalated_tickets.to_csv('reports/escalated_tickets.csv', index=False)

    print("Escalations report saved to 'reports/escalated_tickets.csv'")

    return escalated_tickets








