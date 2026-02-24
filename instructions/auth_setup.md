# Workflow: Authentication Setup

## Purpose
Setup OAuth2 authentication using `credentials.json` to generate `token.json`. This token will be used for subsequent API calls to Gmail and Google Drive.

## Steps
1. Load `credentials.json` from the root directory.
2. Define the required scopes for Gmail (modify settings, labels, drafts) and Google Drive (file metadata and content).
3. Run the OAuth flow (this may open a browser window for user consent).
4. Save the resulting credentials to `token.json`.
5. Verify access by listing Gmail labels and the names of the first few files in Google Drive.

## Scopes Required
- `https://www.googleapis.com/auth/gmail.modify` (Read, write, and delete labels; compose and send drafts)
- `https://www.googleapis.com/auth/drive.file` (Per-file access to files created/opened by the app)
- `https://www.googleapis.com/auth/drive.metadata.readonly` (Read file metadata)

## Expected Result
- A file named `token.json` is created in the root directory.
- Console output confirms successful connection to both Gmail and Drive.
