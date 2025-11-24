""" Test for SLA calculations a"""

import pandas as pd
import pytest 
from pipeline.etl import calculate_sla_metrics

def test_escalation_flag():
    # Test Escalation Flag for tickets exceeding 3 hours resolution time
    data = {
        'Ticket Open Time': [pd.Timestamp('2024-5-08 08:00:00')],
        'Ticket Resp Time': [pd.Timestamp('2024-5-08 08:05:00')],
        'Issue Res Time': [pd.Timestamp('2024-05-08 11:30:00')] # 3.5 hours later
    }
    df = pd.DataFrame(data)

    result = calculate_sla_metrics(df)

    # Calculate SLA metrics
    df_sla = calculate_sla_metrics(df)

    # It should fail resolution SLA and need escalation
    assert result['resolution_sla_pass'].iloc[0] == False
    assert result ['needs_escalation'].iloc[0] == True
    assert result ['resolution_category'].iloc[0] == 'Critical'

def test_no_escalation():
    # Tickets resolved within 3 hours should not be flagged for escalation
    test_data = pd.DataFrame({
        'Ticket Open Time': [pd.Timestamp('2024-5-08 10:00:00')],
        'Ticket Resp Time': [pd.Timestamp('2024-5-08 10:10:00')],
        'Issue Res Time': [pd.Timestamp('2024-5-08 12:00:00')] # 2 hours later
        })
    result = calculate_sla_metrics(test_data)

    # It should pass resolution SLA and not need escalation'
    assert result['resolution_sla_pass'].iloc[0] == True
    assert result ['needs_escalation'].iloc[0] == False
    assert result ['resolution_category'].iloc[0] == 'Fair'
