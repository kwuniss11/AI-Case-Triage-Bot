# Product Requirements Document: Gemini Case Triage Bot

**Project Owner:** Kiara Jean Oca
**Status:** In-Progress (Session 2)
**Version:** 1.0

## 1. Problem Statement
The Oracle NetSuite Escalation Management team handles a high volume of cases daily. Manually identifying which cases need immediate attention based on "Aging Days" and "Last Modified Date" (LMD) is time-consuming and prone to human error. Critically, unstructured text in customer messages often contains indicators of urgency that are missed in simple rule-based sorting.

## 2. Objective
Build an AI-assisted triage tool that:
- Automatically calculates a priority score based on case metadata.
- Uses NLP (simulated for MVP) to identify urgent keywords in customer messages.
- Provides a visual dashboard for PMs to quickly identify and act on high-priority escalations.

## 3. Target Audience
- NetSuite Support Managers
- Escalation Leads
- Product Managers (for resource allocation)

## 4. Key Features (MVP)
### F1: CSV Data Ingestion
- Users can upload a CSV file with Case ID, LMD, Aging Days, and Customer Message.
### F2: Hybrid Prioritization Engine
- **Rule-based:** Score = (Aging * 2) + (LMD * 5).
- **AI-based:** +5 points for each "urgent" keyword (delayed, slow, problem, urgent, error, frustrated).
### F3: Real-time Dashboard
- Sorted table view of all cases.
- Bar chart visualization of priority scores.

## 5. Technical Requirements
- **Frontend:** Streamlit (Python)
- **Data Processing:** Pandas
- **Logic:** Custom Python scoring functions

## 6. Success Metrics
- **Efficiency:** Reduce triage time by 50%.
- **Accuracy:** Ensure 100% of cases with "urgent" keywords are flagged in the Top 10%.
