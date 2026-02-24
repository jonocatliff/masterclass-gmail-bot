import os
import time
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from execution.classification import classify_email
from execution.attachments import get_drive_service, handle_attachments
from dotenv import load_dotenv

load_dotenv()

def test_specific_email(msg_id):
    creds = Credentials.from_authorized_user_file('token.json', ['https://www.googleapis.com/auth/gmail.modify', 'https://www.googleapis.com/auth/drive.file'])
    gmail_service = build('gmail', 'v1', credentials=creds)
    drive_service = get_drive_service(creds)

    print(f"Fetching email {msg_id}...")
    message = gmail_service.users().messages().get(userId='me', id=msg_id).execute()
    
    headers = message['payload']['headers']
    subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
    sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown Sender')
    snippet = message.get('snippet', '')

    print(f"Subject: {subject}")
    print(f"Classification starts...")
    category, label_id = classify_email(subject, sender, snippet)
    print(f"Classified as: {category}")

    print(f"Attachment processing starts...")
    handle_attachments(gmail_service, drive_service, message, category)
    
    print("\nTest complete.")

if __name__ == "__main__":
    # The email ID we saw earlier
    test_specific_email('19c6e283148ea251')
