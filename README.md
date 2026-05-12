# Lab 9 – AI-Based PII Detection

## Project Overview
Data privacy is a top priority in modern data engineering. This lab builds a **PII Detection and Classification Agent** that identifies sensitive information using a hybrid approach: **Deterministic Regex** for common patterns (Emails, Phones) and **Semantic AI** (Groq Llama 3.1 8b) for context-aware classification.

## Objectives
- **Sensitive Data Discovery**: Identify PII across multiple columns.
- **Automated Governance**: Apply classification tags (Confidential, Restricted, Public) based on data sensitivity.
- **Compliance Reporting**: Generate audit-ready JSON reports documenting PII exposure.

## Architecture
1. **Input Layer**: CSV files containing potential PII (Name, Address, Bio, etc.).
2. **Detection Layer**:
    - **Regex Scanner**: Fast, accurate detection of structured strings (Emails, Phones).
    - **AI Classifier**: Analyzes unstructured fields (like 'Bio' or 'Notes') to detect hidden PII or sensitive context.
3. **Classification Layer**: Maps every record to a governance tier.
4. **Output Layer**: A detailed Governance Report in JSON format.

## Implementation Details
- **Tech Stack**: Python, Pandas, Re, Groq API.
- **Patterns**:
    - Email: `\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b`
    - Phone: Support for multiple formats (e.g., 555-0199, 9876543210).
- **AI Model**: `llama-3.1-8b-instant`.

## How to Run
```bash
python pii_scanner.py
```

## Future Improvements
- **Aadhaar/PAN Detection**: Add specific patterns for regional identity numbers.
- **Data Masking**: Automatically mask (e.g., `jo**@example.com`) any field tagged as CONFIDENTIAL.
- **Drift Detection**: Alert when the percentage of CONFIDENTIAL data in a pipeline suddenly spikes.
