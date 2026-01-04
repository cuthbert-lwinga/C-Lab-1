import pandas as pd

# Read Excel file
df = pd.read_excel('/mnt/user-data/uploads/Job_Applications_Tracker.xlsx')

print(f'Total entries: {len(df)}')
print(f'\nColumns: {list(df.columns)}')
print(f'\nCompanies already in tracker:')
print(df['Company'].value_counts())

print(f'\n\nExisting job links (first 20):')
for i, link in enumerate(df['Link'].head(20)):
    print(f'{i+1}. {link}')

print(f'\n\nAll unique links count: {df["Link"].nunique()}')
