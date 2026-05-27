import streamlit as st
import pandas as pd
from textblob import TextBlob

st.title("🚀 Case Triage Dashboard")
st.write("Oracle NetSuite Escalation Management")

# 1. File Upload (Optional Input)
uploaded_file = st.file_uploader("Upload your daily Case CSV (Optional)", type="csv")

# 2. Logic Layer: Real AI Sentiment Analysis using TextBlob
def simulate_ai_analysis(text):
    """Calculates sentiment polarity and returns a weighted priority boost."""
    text_str = str(text)
    polarity = TextBlob(text_str).sentiment.polarity
    if polarity < 0:
        boost = abs(polarity) * 20
    else:
        boost = 0
    return round(boost, 2)

# 3. Data Loading Handler (The Recruiter-Friendly Upgrade!)
if uploaded_file is not None:
    # If the recruiter uploads a file, use it
    df = pd.read_csv(uploaded_file)
    st.success("Using your uploaded CSV file!")
else:
    # Fallback: Create instant mock data so the dashboard is NEVER empty!
    st.info("💡 Showing sample dashboard data. Upload your own CSV above to test custom cases!")
    mock_data = {
        'Case_ID': ['CASE-101', 'CASE-102', 'CASE-103', 'CASE-104'],
        'Aging days': [12, 2, 45, 5],
        'LMD': [3, 0, 7, 1],
        'Customer_Message': [
            "This error is completely breaking our production environment! Urgent help needed!",
            "Just following up on a minor spelling mistake in our NetSuite layout.",
            "System performance is terribly slow today. We are feeling frustrated.",
            "Is there an update on our standard maintenance ticket?"
        ]
    }
    df = pd.DataFrame(mock_data)

# 4. Apply the TextBlob & Scoring Logic (Works on uploaded OR mock data!)
df['AI_Sentiment_Boost'] = df['Customer_Message'].apply(simulate_ai_analysis)
df['Priority_Score'] = (df['Aging days'] * 2) + (df['LMD'] * 5) + df['AI_Sentiment_Boost']

# Sort data so high-priority items always sit at the top
df_sorted = df.sort_values(by='Priority_Score', ascending=False)

# 5. Display the "Dashboard"
st.subheader("High Priority Escalations (NLP Enabled)")
st.dataframe(df_sorted)

# 6. Visualizing
st.subheader("Priority Distribution Score")
st.bar_chart(df_sorted[['Case_ID', 'Priority_Score']].set_index('Case_ID'))