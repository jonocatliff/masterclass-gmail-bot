import os
import time
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from classification import classify_email
from dotenv import load_dotenv

load_dotenv()

def test_last_email():
    if not os.path.exists('token.json'):
        print("Error: token.json not found.")
        return

    creds = Credentials.from_authorized_user_file('token.json', ['https://www.googleapis.com/auth/gmail.modify'])
    service = build('gmail', 'v1', credentials=creds)

    print("Fetching the most recent email...")
    results = service.users().messages().list(userId='me', maxResults=1).execute()
    messages = results.get('messages', [])

    if not messages:
        print("No emails found in this account.")
        return

    msg_id = messages[0]['id']
    message = service.users().messages().get(userId='me', id=msg_id).execute()
    
    headers = message['payload']['headers']
    subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
    sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown Sender')
    snippet = message.get('snippet', '')

    print(f"\n--- Testing Classification on Latest Email ---")
    print(f"ID: {msg_id}")
    print(f"From: {sender}")
    print(f"Subject: {subject}")
    print(f"Snippet: {snippet[:100]}...")

    category, label_id = classify_email(subject, sender, snippet)
    print(f"\nRESULT:")
    print(f"Category: {category}")
    print(f"Label ID: {label_id}")

    # ACTUALLY APPLY LABELS
    processed_label_id = 'Label_7' # ai_processed
    labels_to_add = [label_id, processed_label_id]
    
    try:
        service.users().messages().modify(
            userId='me', 
            id=msg_id, 
            body={'addLabelIds': labels_to_add}
        ).execute()
        print(f"\nSUCCESS: Applied labels '{category}' and 'ai_processed' to the email.")
    except Exception as e:
        print(f"Failed to apply labels: {e}")

if __name__ == "__main__":
    test_last_email()
