import os
import json

def analyze_log(records):
    # Ensure the 'reports' directory exists
    os.makedirs('reports', exist_ok=True)
    
    report_data = {}  # Your analysis result here
    # Save the report
    with open('reports/report.json', 'w', encoding='utf-8') as f:
        json.dump(report_data, f, indent=4)
    
    return report_data
