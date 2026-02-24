import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

# Label Mapping based on email_labels.md
LABEL_MAP = {
    "Accounting": "Label_6104253795569672932",
    "Personal": "Label_4989457191661907573",
    "Sales": "Label_5547286397672346922",
    "Misc": "Label_4704675443450905433"
}

def classify_email(subject, sender, snippet):
    """Uses Gemini to classify an email into one of the specified categories."""
    if not api_key:
        print("Warning: GEMINI_API_KEY not found in .env. Defaulting to Misc.")
        return "Misc", LABEL_MAP["Misc"]

    model = genai.GenerativeModel('gemini-2.0-flash')
    
    prompt = f"""
    You are an expert email classifier. Classify the following email into exactly one of these categories:
    - Accounting: Invoices, receipts, bank alerts, financial statements.
    - Personal: Direct communications from people, family, or personal threads.
    - Sales: Inbound leads, sales inquiries, business development.
    - Misc: Anything else, or if you are unsure.

    Email Details:
    From: {sender}
    Subject: {subject}
    Snippet: {snippet}

    Return ONLY the category name (Accounting, Personal, Sales, or Misc).
    If you are unsure or confidence is low, return Misc.
    """

    try:
        response = model.generate_content(prompt)
        category = response.text.strip()
        
        # Validate response
        if category in LABEL_MAP:
            return category, LABEL_MAP[category]
        else:
            print(f"Gemini returned unknown category: {category}. Defaulting to Misc.")
            return "Misc", LABEL_MAP["Misc"]
            
    except Exception as e:
        print(f"Error calling Gemini: {e}. Defaulting to Misc.")
        return "Misc", LABEL_MAP["Misc"]
