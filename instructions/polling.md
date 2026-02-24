# Workflow: Gmail Polling & Processing

## Purpose
To continuously monitor the Gmail inbox for new, unprocessed emails and mark them as processed after handling.

## Steps
1. **Label Check**: Ensure the `ai_processed` label exists in the user's Gmail account. Create it if it doesn't.
2. **Polling**:
    - Run every 60 seconds.
    - Search for messages received within the last 60 seconds.
    - Query: `after:{timestamp} -label:ai_processed`
3. **Fetch Metadata**: For each message found, retrieve the Subject, Sender, and Snippet.
4. **Mark as Processed**:
    - Add the label `ai_processed` to the message.
    - Ensure the message remains in the INBOX and is NOT marked as READ.
5. **Log Action**: Print the details of processed emails to the console.

## Constraints
- Do not remove from `INBOX`.
- Do not remove `UNREAD` status.
- Idempotent: Only process emails without the `ai_processed` label.
