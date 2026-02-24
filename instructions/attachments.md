# Workflow: Attachment Handling

## Purpose
To automatically upload attachments from classified emails into organized Google Drive folders.

## Steps
1. **Initialize Drive Support**:
    - Ensure the root folder "Gmail Attachments" exists.
    - Ensure subfolders for "Accounting", "Personal", "Sales", and "Misc" exist inside the root.
2. **Download Attachments**:
    - For each message, check if the payload contains `parts`.
    - Iterate through parts to find attachments.
    - Download attachment content using `users.messages.attachments.get`.
3. **Duplicate Prevention**:
    - Before uploading, search the target Drive folder for a file with the same name.
    - If a file with the same name already exists in that specific subfolder, skip the upload.
4. **Upload**:
    - Upload the file to the corresponding subfolder.
    - Folder mapping:
        - "Accounting" -> /Gmail Attachments/Accounting
        - "Personal" -> /Gmail Attachments/Personal
        - "Sales" -> /Gmail Attachments/Sales
        - "Misc" -> /Gmail Attachments/Misc

## Constraints
- Do not upload the same file twice to the same folder.
- Only process attachments for emails returned by the current poll.
