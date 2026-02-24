# Workflow: Google Drive Structure Setup

## Purpose
To create the necessary folder hierarchy in Google Drive for storing email attachments based on their classification.

## Steps
1. **Root Folder**: Search for a folder named "Gmail Attachments" in the root of Google Drive.
2. **Create Root**: If it doesn't exist, create it. Store its ID.
3. **Subfolders**: Read the categories from `gmail_labels.md`.
4. **Create Subfolders**: For each category (Primary, Promotions, Social, etc.), check if a subfolder exists inside "Gmail Attachments".
5. **Initialization**: Create any missing subfolders.
6. **Verification**: Log the final folder mapping (Label Name -> Drive Folder ID).

## Expected Result
- A folder named "Gmail Attachments" exists in Drive.
- Subfolders for all categories in `gmail_labels.md` exist inside the root folder.
