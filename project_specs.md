# AI Gmail Processing Bot - Project Specs

## Overview
An agentic automation system that polls Gmail every 60 seconds to process new emails. The system uses AI to categorize emails, handle attachments by saving them to specific Google Drive folders, and generate draft replies for personal threads, all while maintaining the original inbox state (unread and present).

## Inputs
- Incoming Gmail messages (received within the last 60 seconds).
- Email metadata (sender, subject, body, thread ID).
- Email attachments (if present).
- `gmail_labels.md` for classification logic.

## Workflows
1. **Polling & Fetching**: 
    - Triggered every 60 seconds.
    - Filter: `received within last 60s` AND `NOT label:ai_processed`.
2. **Classification & Labeling**:
    - Analyze email content against `gmail_labels.md`.
    - Apply category label (e.g., Finance, Travel) or default Gmail category.
    - Apply `ai_processed` label to prevent re-processing.
3. **Attachment Management**:
    - If attachments exist, upload to Google Drive.
    - Path: `Gmail Attachments/{LabelName}/{FileName}`.
4. **Draft Generation**:
    - If classified as "Personal", generate an AI draft reply.
    - Attach draft to the thread; do not send.

## Tools
- **Gmail API**: Fetching, labeling, and drafting.
- **Google Drive API**: Folder creation and attachment storage.
- **Python**: Core logic and execution.
- **LLM (e.g., Gemini/OpenAI)**: Email classification and draft writing.
- **Python-dotenv**: Managing credentials in `.env`.

## Expected Outputs
- Emails labeled with specific categories.
- Emails labeled with `ai_processed`.
- Attachments organized in Google Drive.
- Draft replies created for personal emails.

## Data Storage
- **Google Drive**: For persistent attachment storage.
- **Gmail**: For thread-based labels and drafts.
- **No local DB**: State is managed via Gmail labels (`ai_processed`).

## Deployment
- Designed for execution as an agentic workflow (local or cloud-based Python runner).

## Definition of Done
- [ ] Polling runs successfully every 60 seconds.
- [ ] Only emails from the last 60s are fetched.
- [ ] `ai_processed` label is applied to all handled emails.
- [ ] Emails containing `ai_processed` are skipped in subsequent runs.
- [ ] Custom labels/categories are applied correctly based on content.
- [ ] Attachments are saved to the correct Drive subfolder (Label-based).
- [ ] Personal emails have a generated draft attached to the thread.
- [ ] Emails remain "Unread" and in the "Primary" inbox.
- [ ] `gmail_labels.md` exists and contains 10 examples per label.
