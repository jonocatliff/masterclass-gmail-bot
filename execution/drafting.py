import os
import base64
from email.mime.text import MIMEText
import google.generativeai as genai
from googleapiclient.errors import HttpError
from dotenv import load_dotenv

load_dotenv()

def generate_reply_content(subject, sender, snippet):
    """Uses Gemini to generate a friendly reply to a personal email."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "Hey, thanks for the email! I'll get back to you soon."

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.0-flash')
    
    prompt = f"""
    You are an AI assistant helping me manage my personal emails. 
    Write a brief, friendly, and helpful draft reply to the following email.
    Keep it concise (1-3 sentences) and polite.
    
    Email Details:
    From: {sender}
    Subject: {subject}
    Snippet: {snippet}

    Output ONLY the body of the reply. Do not include subject lines or sign-offs like 'Best regards' unless it feels very natural.
    """

    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"Error generating draft content: {e}")
        return "Thanks for your email. I've received it and will reply properly soon."

def create_draft(service, msg_id, thread_id, subject, sender, snippet):
    """Creates a draft reply attached to the original thread."""
    
    # 1. Check if a draft already exists in this thread
    try:
        drafts_res = service.users().drafts().list(userId='me', q=f"threadId:{thread_id}").execute()
        if drafts_res.get('drafts'):
            print(f"  -> Draft already exists for thread: {thread_id}. Skipping.")
            return
    except HttpError as error:
        print(f"Error checking drafts: {error}")

    # 2. Generate Reply
    reply_text = generate_reply_content(subject, sender, snippet)
    
    # 3. Construct Email
    message = MIMEText(reply_text)
    message['to'] = sender
    message['subject'] = f"Re: {subject}"
    
    # Encode for Gmail API
    raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
    
    draft_body = {
        'message': {
            'threadId': thread_id,
            'raw': raw_message
        }
    }

    # 4. Create Draft
    try:
        draft = service.users().drafts().create(userId='me', body=draft_body).execute()
        print(f"  -> Draft created successfully (ID: {draft['id']}) for thread: {thread_id}")
        return draft
    except HttpError as error:
        print(f"An error occurred creating draft: {error}")
        return None
