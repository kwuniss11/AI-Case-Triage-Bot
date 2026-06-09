import pandas as pd
from textblob import TextBlob

# 1. Load the data
df = pd.read_csv('cases.csv')

# 2. Hybrid NLP Scoring Logic
def get_ai_boost(message):
    # Sentiment boost
    polarity = TextBlob(str(message)).sentiment.polarity
    sentiment_boost = round(abs(polarity) * 20, 2) if polarity < 0 else 0
    
    # Keyword boost
    urgent_keywords = ['delayed', 'slow', 'problem', 'urgent', 'error', 'frustrated']
    keyword_boost = sum(5 for word in urgent_keywords if word in str(message).lower())
    
    return sentiment_boost + keyword_boost

# 3. Apply Prioritization Logic
df['AI_Boost'] = df['Customer_Message'].apply(get_ai_boost)
df['Priority_Score'] = (df['Aging days'] * 2) + (df['LMD'] * 5) + df['AI_Boost']

# 4. Sort and Print Report
sorted_cases = df.sort_values(by='Priority_Score', ascending=False)

print("--- AI-POWERED DAILY PRIORITIZATION REPORT ---")
print(sorted_cases[['Case_ID', 'Priority_Score', 'AI_Boost', 'Customer_Message']].head(10))