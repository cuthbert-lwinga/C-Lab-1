import pandas as pd
from datetime import datetime
import os

# Create directory if it doesn't exist
os.makedirs('/mnt/user-data/uploads', exist_ok=True)

# Define Excel structure
columns = [
    'Company',
    'Position',
    'Link',
    'Location',
    'Salary',
    'Tech Stack',
    'Experience Required',
    'Visa Sponsorship',
    'Resume Type',
    'Fit Score',
    'Status',
    'Notes',
    'Date Found',
    'Date Applied'
]

# Create empty DataFrame with these columns
df = pd.DataFrame(columns=columns)

# Save to Excel
excel_path = '/mnt/user-data/uploads/Job_Applications_Tracker.xlsx'
df.to_excel(excel_path, index=False, engine='openpyxl')

print(f"Created Excel tracker at: {excel_path}")
print(f"Columns: {list(df.columns)}")
