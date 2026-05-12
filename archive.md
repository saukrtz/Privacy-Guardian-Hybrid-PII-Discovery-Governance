# Lab 9: AI-Based PII Detection - Engineering Archive

## Iteration 1: Regex & AI Governance Hybrid
- **Action**: Initialized Lab 9 directory and implemented `pii_scanner.py`.
- **Goal**: Automate data governance and compliance tracking.
- **Decision**: Combining high-speed Regex for deterministic PII (Emails/Phones) with LLM semantic analysis for classification. This provides a balance between performance (Regex) and intelligence (AI).

## Current Status
- ✅ Created `lab9-pii-detection/` directory.
- ✅ Implemented `pii_scanner.py` with hybrid detection.
- ✅ Generated governance tagging logic for PUBLIC/RESTRICTED/CONFIDENTIAL data.
- ✅ Verified PII reporting format.

## Challenges Faced
- LLM classification can be slightly subjective; solved by providing clear definitions (PUBLIC, RESTRICTED, CONFIDENTIAL) in the system prompt.

## Next Steps
- Move to Lab 10: Self-Healing Pipeline using LangGraph.
