# Workflow: AI Email Classification

## Purpose
To use Gemini AI to categorize emails based on their content and assign them to specific Gmail labels.

## Classification Rules
- **Categories**:
  - `Accounting` (mapped to 'Account')
  - `Personal`
  - `Sales`
  - `Misc` (Default)
- **Prompt Logic**:
  - Read the `Subject` and `Snippet` of the email.
  - Compare against definitions in `email_labels.md`.
  - Return ONLY the category name.
  - If unsure or confidence is low, return `Misc`.

## Execution Steps
1. Initialize Gemini with `GEMINI_API_KEY` from `.env`.
2. Construct a prompt including the email metadata and category descriptions.
3. Call Gemini Pro.
4. Return the classification result to the polling engine.
5. Mapping:
   - "Accounting" -> `Label_6104253795569672932`
   - "Personal" -> `Label_4989457191661907573`
   - "Sales" -> `Label_5547286397672346922`
   - "Misc" -> `Label_4704675443450905433`
