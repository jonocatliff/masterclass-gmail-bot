import os.path
import time
from datetime import datetime
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from execution.classification import classify_email
from execution.drafting import create_draft
from execution.attachments import get_drive_service, handle_attachments

# If modifying these scopes, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

def get_gmail_service():
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            print("Error: token.json not found or invalid. Please run auth_setup.py first.")
            return None
    return build('gmail', 'v1', credentials=creds)

def ensure_ai_processed_label(service):
    """Ensures the 'ai_processed' label exists. Returns the label ID."""
    try:
        results = service.users().labels().list(userId='me').execute()
        labels = results.get('labels', [])
        for label in labels:
            if label['name'] == 'ai_processed':
                return label['id']
        
        # Label doesn't exist, create it (ID: Label_7 as found previously)
        print("Creating 'ai_processed' label...")
        label_object = {
            'name': 'ai_processed',
            'labelListVisibility': 'labelShow',
            'messageListVisibility': 'show'
        }
        created_label = service.users().labels().create(userId='me', body=label_object).execute()
        return created_label['id']
    except HttpError as error:
        print(f'An error occurred checking/creating label: {error}')
        return None

def poll_and_process():
    service = get_gmail_service()
    if not service:
        return
    
    # Initialize Drive service
    creds = Credentials.from_authorized_user_file('token.json', ['https://www.googleapis.com/auth/drive.file'])
    drive_service = get_drive_service(creds)

    # Use the known ID Label_7 if possible, or ensure it exists
    processed_label_id = 'Label_7' 
    
    print(f"\n--- Polling Cycle: {datetime.now().strftime('%H:%M:%S')} ---")
    
    # Calculate timestamp for 60 seconds ago
    sixty_seconds_ago = int(time.time() - 60)
    query = f"after:{sixty_seconds_ago} -label:ai_processed"
    
    try:
        results = service.users().messages().list(userId='me', q=query).execute()
        messages = results.get('messages', [])

        if not messages:
            print("No new emails found in the last 60 seconds.")
            return

        print(f"Found {len(messages)} new email(s) to process.")

        for msg in messages:
            # 1. Fetch message details
            message = service.users().messages().get(userId='me', id=msg['id']).execute()
            
            headers = message['payload']['headers']
            subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
            sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown Sender')
            snippet = message.get('snippet', '')

            print(f"Processing: '{subject}' from {sender}")

            # 2. AI CLASSIFICATION
            category, category_label_id = classify_email(subject, sender, snippet)
            print(f"  -> Classified as: {category}")

            # 3. DRAFT GENERATION (For Personal emails)
            if category == "Personal":
                print(f"  -> Generating draft reply for Personal email...")
                thread_id = message.get('threadId')
                create_draft(service, msg['id'], thread_id, subject, sender, snippet)

            # 4. ATTACHMENT HANDLING
            handle_attachments(service, drive_service, message, category)

            # 5. APPLY LABELS
            # Add classification label AND ai_processed label
            labels_to_add = [category_label_id, processed_label_id]
            
            service.users().messages().modify(
                userId='me', 
                id=msg['id'], 
                body={'addLabelIds': labels_to_add}
            ).execute()
            print(f"  -> Applied labels: {category} and ai_processed")

    except HttpError as error:
        print(f'An error occurred during polling: {error}')

if __name__ == '__main__':
    # Initial Polling
    poll_and_process()
