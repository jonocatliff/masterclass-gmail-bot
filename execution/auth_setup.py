import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# If modifying these scopes, delete the file token.json.
SCOPES = [
    'https://www.googleapis.com/auth/gmail.modify',
    'https://www.googleapis.com/auth/drive.file',
    'https://www.googleapis.com/auth/drive.metadata.readonly'
]

def main():
    """Shows basic usage of the Gmail and Drive APIs.
    Lists the user's Gmail labels and first 5 Drive files.
    """
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists('credentials.json'):
                print("Error: credentials.json not found in the root directory.")
                return
            
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Save the credentials for the next run
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    try:
        # Call the Gmail API
        gmail_service = build('gmail', 'v1', credentials=creds)
        results = gmail_service.users().labels().list(userId='me').execute()
        labels = results.get('labels', [])

        print("\n--- Gmail Verification ---")
        if not labels:
            print('No labels found.')
        else:
            print(f'Successfully connected! Found {len(labels)} labels.')
            print('First 5 labels:')
            for label in labels[:5]:
                print(f"- {label['name']}")

        # Call the Drive API
        drive_service = build('drive', 'v3', credentials=creds)
        results = drive_service.files().list(
            pageSize=5, fields="nextPageToken, files(id, name)").execute()
        items = results.get('files', [])

        print("\n--- Google Drive Verification ---")
        if not items:
            print('No files found.')
        else:
            print('Successfully connected! First 5 files:')
            for item in items:
                print(f"- {item['name']} ({item['id']})")

    except HttpError as error:
        print(f'An error occurred: {error}')

if __name__ == '__main__':
    main()
