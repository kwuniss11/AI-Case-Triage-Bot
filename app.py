import streamlit as st
import pandas as pd
from textblob import TextBlob
import os
import google.generativeai as genai
import json

st.set_page_config(page_title="AI Case Triage Bot", page_icon="🚀", layout="wide")

st.title("🚀 AI Case Triage Dashboard")
st.markdown("### Oracle NetSuite Escalation Management Optimization")
st.write("This tool uses NLP and LLMs to scan customer messages and metadata to prioritize the most urgent escalations.")

# --- SIDEBAR: Strategy & Filters ---
st.sidebar.header("🛠️ Strategy Controls")

# 1. Gemini AI Integration
st.sidebar.subheader("🤖 Advanced AI Settings")

# Check for API key in Streamlit Secrets (for Cloud Deployment) or local DEMO_KEY
default_key = ""
if "GEMINI_API_KEY" in st.secrets:
    default_key = st.secrets["GEMINI_API_KEY"]

gemini_api_key = st.sidebar.text_input("Enter Gemini API Key", value=default_key, type="password")
enable_gemini = st.sidebar.toggle("Enable Gemini Contextual Analysis", value=False)

if enable_gemini and not gemini_api_key:
    st.sidebar.warning("Please enter an API key to enable Gemini features.")

# 2. File Upload (Optional)
uploaded_file = st.sidebar.file_uploader("Upload your own Case CSV", type="csv")

# --- LOGIC: Load Data ---
@st.cache_data
def load_data(file):
    return pd.read_csv(file)

# Decide which data to use
if uploaded_file is not None:
    df = load_data(uploaded_file)
    st.sidebar.success("Using uploaded data!")
else:
    # Fallback to the local cases.csv for a "Demo Mode"
    if os.path.exists('cases.csv'):
        df = load_data('cases.csv')
        st.sidebar.info("💡 Showing Demo Data. Upload a CSV to test your own.")
    else:
        st.error("No data found. Please upload a 'cases.csv' file.")
        st.stop()

# --- LOGIC: NLP Sentiment & Keyword Analysis ---
def get_gemini_insights(message, api_key):
    """Calls Gemini API to get contextual urgency, category, and summary."""
    if not api_key:
        return {"urgency": 0, "category": "N/A", "summary": "N/A"}
    
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-pro')
        
        prompt = f"""
        Analyze the following customer support escalation message. 
        Provide the output in JSON format with exactly these keys:
        - "urgency": a number from 1 to 10 based on business impact and frustration.
        - "category": a short category (e.g., System Outage, UI Bug, Delayed Order, General Query).
        - "summary": a 1-sentence TL;DR of the message.

        Message: "{message}"
        """
        
        response = model.generate_content(prompt)
        # Clean response text in case of markdown formatting
        text = response.text.strip().replace('```json', '').replace('```', '')
        return json.loads(text)
    except Exception as e:
        return {"urgency": 0, "category": "Error", "summary": str(e)}

def get_keyword_boost(text):
    """Adds +5 points for each urgent keyword found in the message (PRD F2)."""
    urgent_keywords = ['delayed', 'slow', 'problem', 'urgent', 'error', 'frustrated']
    boost = 0
    text_lower = str(text).lower()
    for word in urgent_keywords:
        if word in text_lower:
            boost += 5
    return boost

def get_sentiment_boost(text):
    """Calculates sentiment polarity and returns a weighted priority boost."""
    polarity = TextBlob(str(text)).sentiment.polarity
    if polarity < 0:
        # Scale: max frustration (-1.0) gives +20 points
        return round(abs(polarity) * 20, 2)
    return 0.0

# Apply the logic to the dataframe
df['AI_Sentiment_Boost'] = df['Customer_Message'].apply(get_sentiment_boost)
df['AI_Keyword_Boost'] = df['Customer_Message'].apply(get_keyword_boost)

# Gemini Integration
if enable_gemini and gemini_api_key:
    with st.spinner("Analyzing messages with Gemini..."):
        # We use a progress bar or status for a better UX
        insights = []
        for msg in df['Customer_Message']:
            insights.append(get_gemini_insights(msg, gemini_api_key))
        
        df_insights = pd.DataFrame(insights)
        df['Gemini_Urgency'] = df_insights['urgency']
        df['AI_Category'] = df_insights['category']
        df['AI_Summary'] = df_insights['summary']
        
        # New Scoring Formula: Rule-based + Sentiment + Keywords + Gemini Urgency (weighted x5)
        df['Priority_Score'] = (df['Aging days'] * 2) + (df['LMD'] * 5) + \
                               df['AI_Sentiment_Boost'] + df['AI_Keyword_Boost'] + \
                               (df['Gemini_Urgency'] * 5)
else:
    df['Priority_Score'] = (df['Aging days'] * 2) + (df['LMD'] * 5) + \
                           df['AI_Sentiment_Boost'] + df['AI_Keyword_Boost']
    df['Gemini_Urgency'] = 0
    df['AI_Category'] = "N/A"
    df['AI_Summary'] = "N/A"

# --- SIDEBAR: Dynamic Filters ---
st.sidebar.subheader("Segment Analysis")
all_types = df['Customer_Type'].unique().tolist()
selected_types = st.sidebar.multiselect("Filter by Customer Segment", all_types, default=all_types)

# Filter the dataframe based on selection
filtered_df = df[df['Customer_Type'].isin(selected_types)].copy()

# --- MAIN DASHBOARD VIEW ---
# Top Level Metrics
m_col1, m_col2, m_col3 = st.columns(3)
with m_col1:
    st.metric("Total Cases", len(filtered_df))
with m_col2:
    st.metric("High Priority (>50)", len(filtered_df[filtered_df['Priority_Score'] > 50]))
with m_col3:
    st.metric("Avg Priority Score", round(filtered_df['Priority_Score'].mean(), 1))

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("🔥 High Priority Escalation Queue")
    # Sort by Priority Score
    sorted_df = filtered_df.sort_values(by='Priority_Score', ascending=False)
    
    # Stylized Dataframe - Dynamic Columns based on Gemini toggle
    cols_to_show = ['Case_ID', 'Customer_Type', 'Priority_Score', 'AI_Sentiment_Boost', 'AI_Keyword_Boost']
    if enable_gemini and gemini_api_key:
        cols_to_show += ['Gemini_Urgency', 'AI_Category', 'AI_Summary']
    else:
        cols_to_show += ['Customer_Message']

    st.dataframe(
        sorted_df[cols_to_show],
        use_container_width=True,
        hide_index=True
    )
    
    # Download Button
    csv = sorted_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Prioritized Report",
        data=csv,
        file_name='prioritized_cases.csv',
        mime='text/csv',
    )

with col2:
    st.subheader("📊 Priority Distribution")
    st.bar_chart(sorted_df.set_index('Case_ID')['Priority_Score'])

# --- PRODUCT INSIGHTS ---
st.divider()
st.subheader("🧠 AI PM Insights")
st.write("""
This dashboard demonstrates a **Multi-Layered Hybrid Prioritization Model**:
1. **Rule-Based:** Uses standard metadata like 'Aging days' (Time since open) and 'LMD' (Last Modified).
2. **NLP-Based (Sentiment & Keywords):** Uses TextBlob and pattern matching for rapid, low-cost urgency detection.
3. **LLM-Based (Gemini Pro):** Provides deep contextual understanding, automated categorization, and executive summaries.
4. **Strategic Segmentation:** Allows managers to isolate Enterprise vs. SMB risks and act on AI-driven recommendations.
""")
