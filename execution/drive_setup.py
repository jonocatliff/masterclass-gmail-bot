import os.path
import re
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# If modifying these scopes, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/drive.file']

def get_drive_service():
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            print("Error: token.json not found or invalid. Please run auth_setup.py first.")
            return None
    return build('drive', 'v3', credentials=creds)

def get_labels_from_file(filepath):
    """Parses gmail_labels.md for category names."""
    labels = []
    if not os.path.exists(filepath):
        return labels
    
    with open(filepath, 'r') as f:
        content = f.read()
        # Find all H3 headers (e.g., ### Primary)
        matches = re.findall(r'### ([\w\s/]+)', content)
        for match in matches:
            label = match.strip()
            if label and label != "Processed (Required)":
                labels.append(label)
    return list(set(labels)) # Unique labels

def ensure_folder(service, name, parent_id=None):
    """Checks if a folder exists, creates it if not. Returns folder ID."""
    query = f"name = '{name}' and mimeType = 'application/vnd.google-apps.folder' and trashed = false"
    if parent_id:
        query += f" and '{parent_id}' in parents"
    else:
        query += " and 'root' in parents"
        
    try:
        results = service.files().list(q=query, spaces='drive', fields='files(id, name)').execute()
        files = results.get('files', [])
        
        if files:
            print(f"Folder '{name}' already exists: {files[0]['id']}")
            return files[0]['id']
        
        # Not found, create it
        print(f"Creating folder '{name}'...")
        file_metadata = {
            'name': name,
            'mimeType': 'application/vnd.google-apps.folder'
        }
        if parent_id:
            file_metadata['parents'] = [parent_id]
            
        folder = service.files().create(body=file_metadata, fields='id').execute()
        return folder.get('id')
    except HttpError as error:
        print(f'An error occurred: {error}')
        return None

def main():
    service = get_drive_service()
    if not service:
        return

    # 1. Ensure Root Folder
    root_folder_id = ensure_folder(service, "Gmail Attachments")
    if not root_folder_id:
        print("Failed to ensure root folder.")
        return

    # 2. Get categories from gmail_labels.md
    categories = get_labels_from_file('gmail_labels.md')
    print(f"Categories found in gmail_labels.md: {categories}")

    # 3. Ensure Subfolders
    folder_mapping = {}
    for cat in categories:
        folder_id = ensure_folder(service, cat, parent_id=root_folder_id)
        if folder_id:
            folder_mapping[cat] = folder_id

    print("\n--- Drive Setup Complete ---")
    print("Folder Mapping:")
    for cat, fid in folder_mapping.items():
        print(f"  {cat}: {fid}")

if __name__ == '__main__':
    main()
