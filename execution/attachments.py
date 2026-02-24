import os
import io
import base64
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseUpload
from googleapiclient.errors import HttpError

def get_drive_service(creds):
    return build('drive', 'v3', credentials=creds)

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
            return files[0]['id']
        
        file_metadata = {'name': name, 'mimeType': 'application/vnd.google-apps.folder'}
        if parent_id:
            file_metadata['parents'] = [parent_id]
            
        folder = service.files().create(body=file_metadata, fields='id').execute()
        return folder.get('id')
    except HttpError as error:
        print(f'Error ensuring folder {name}: {error}')
        return None

def file_exists_in_folder(service, filename, folder_id):
    """Checks if a filename already exists in the target folder."""
    query = f"name = '{filename}' and '{folder_id}' in parents and trashed = false"
    try:
        results = service.files().list(q=query, spaces='drive', fields='files(id, name)').execute()
        return len(results.get('files', [])) > 0
    except HttpError:
        return False

def handle_attachments(gmail_service, drive_service, message, category):
    """Processes and uploads attachments for a given message."""
    payload = message.get('payload', {})
    parts = payload.get('parts', [])
    
    if not parts:
        return

    # 1. Setup Folder Structure
    root_id = ensure_folder(drive_service, "Gmail Attachments")
    if not root_id: 
        print("  -> ERROR: Could not find or create 'Gmail Attachments' root folder.")
        return
    
    # Map 'Accounting' to 'Account' folder name as per user preference
    target_folder_name = "Account" if category == "Accounting" else category
    
    target_folder_id = ensure_folder(drive_service, target_folder_name, parent_id=root_id)
    if not target_folder_id:
        print(f"  -> ERROR: Could not find or create '{target_folder_name}' subfolder.")
        return

    print(f"  -> Target folder: {target_folder_name} (ID: {target_folder_id})")

    for part in parts:
        filename = part.get('filename')
        if not filename:
            continue

        attachment_id = part.get('body', {}).get('attachmentId')
        if not attachment_id:
            continue

        # Check for duplicates skip
        if file_exists_in_folder(drive_service, filename, target_folder_id):
            print(f"  -> Attachment '{filename}' already exists in Drive. Skipping.")
            continue

        try:
            # Download
            attachment = gmail_service.users().messages().attachments().get(
                userId='me', messageId=message['id'], id=attachment_id).execute()
            data = base64.urlsafe_b64decode(attachment['data'].encode('UTF-8'))

            # Upload to Drive
            file_metadata = {
                'name': filename,
                'parents': [target_folder_id]
            }
            media = MediaIoBaseUpload(io.BytesIO(data), mimetype=part.get('mimeType'), resumable=True)
            
            drive_file = drive_service.files().create(
                body=file_metadata, media_body=media, fields='id').execute()
            print(f"  -> Uploaded attachment: {filename} to {target_folder_name} (ID: {drive_file['id']})")

        except Exception as e:
            print(f"  -> Failed to process attachment {filename}: {e}")
