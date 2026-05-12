import pandas as pd
import re
import os
import json
from groq import Groq
from dotenv import load_dotenv

# Load credentials
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Configuration
DATA_PATH = "data/users_sensitive.csv"
REPORT_PATH = "reports/pii_governance_report.json"

# Regex Patterns
EMAIL_PATTERN = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
PHONE_PATTERN = r'\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b|\b\d{10}\b'

def classify_sensitivity(row_text):
    """Uses AI to classify the sensitivity of a data row."""
    prompt = f"""
    Analyze the following data record and classify its sensitivity level.
    Levels:
    - PUBLIC: No PII or sensitive info.
    - RESTRICTED: Business info, non-identifiable.
    - CONFIDENTIAL: Contains clear PII (Name, Email, Phone, Address).
    
    Return ONLY the classification label (PUBLIC, RESTRICTED, or CONFIDENTIAL).
    
    Data: {row_text}
    Classification:
    """
    
    try:
        completion = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.1-8b-instant",
            temperature=0,
        )
        return completion.choices[0].message.content.strip().upper()
    except Exception as e:
        return f"ERROR: {e}"

def run_pii_scan():
    print("🛡️ Starting AI-Based PII Detection Agent...")
    os.makedirs("reports", exist_ok=True)

    # 1. Load Data
    df = pd.read_csv(DATA_PATH)
    
    # 2. Regex Detection
    print("🔍 Running Regex Scanner for Emails and Phones...")
    df['has_email'] = df['email'].apply(lambda x: bool(re.search(EMAIL_PATTERN, str(x))))
    df['has_phone'] = df['phone'].apply(lambda x: bool(re.search(PHONE_PATTERN, str(x))))

    # 3. AI Classification
    print("🤖 Running AI Classifier for Governance Tagging...")
    classifications = []
    for idx, row in df.iterrows():
        row_str = f"Name: {row['name']}, Email: {row['email']}, Phone: {row['phone']}, Address: {row['address']}, Bio: {row['bio']}"
        tag = classify_sensitivity(row_str)
        print(f"Row {idx+1}: {tag}")
        classifications.append(tag)
    
    df['governance_tag'] = classifications

    # 4. Generate Governance Report
    summary = df['governance_tag'].value_counts().to_dict()
    report = {
        "total_records": len(df),
        "pii_summary": summary,
        "details": df[['id', 'name', 'governance_tag', 'has_email', 'has_phone']].to_dict(orient='records')
    }

    with open(REPORT_PATH, "w") as f:
        json.dump(report, f, indent=4)
    
    print(f"📄 Governance report generated: {REPORT_PATH}")
    print(f"📊 Summary: {summary}")

if __name__ == "__main__":
    run_pii_scan()
