import pandas as pd
from datetime import datetime

# 1. Load the data
df = pd.read_csv('cases.csv')

# 2. Rule-Based Prioritization matching your exact CSV headers
df['Priority_Score'] = (df['Aging days'] * 2) + (df['LMD'] * 5)

# 3. Sort by priority
sorted_cases = df.sort_values(by='Priority_Score', ascending=False)

print("--- DAILY PRIORITIZATION REPORT ---")
print(sorted_cases[['Case_ID', 'Priority_Score', 'Customer_Message']])