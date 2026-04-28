import os
import base64
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from bs4 import BeautifulSoup

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']


def authenticate_gmail():
    """Authenticate Gmail account using OAuth 2.0 (single-account)."""
    os.makedirs("data/tokens", exist_ok=True)
    token_file = "data/tokens/token.json"

    creds = None
    if os.path.exists(token_file):
        creds = Credentials.from_authorized_user_file(token_file, SCOPES)

    if not creds or not creds.valid:
        if not os.path.exists('credentials.json'):
            raise FileNotFoundError(
                "credentials.json not found. Please download from Google Cloud Console.\n"
                "Visit: https://console.cloud.google.com/apis/credentials"
            )
        flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
        creds = flow.run_local_server(port=0)
        with open(token_file, 'w') as token:
            token.write(creds.to_json())

    return build('gmail', 'v1', credentials=creds)


def get_email_body(payload):
    """Extract email body from payload."""
    body = ""
    if 'parts' in payload:
        for part in payload['parts']:
            if part['mimeType'] == 'text/plain' and 'data' in part['body']:
                body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8', errors='ignore')
                break
            elif part['mimeType'] == 'text/html' and 'data' in part['body']:
                html_content = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8', errors='ignore')
                soup = BeautifulSoup(html_content, 'html.parser')
                body = soup.get_text()
                break
    elif 'body' in payload and 'data' in payload['body']:
        try:
            body = base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8', errors='ignore')
        except Exception:
            body = "Unable to decode email body"

    return body[:1000]  # Limit to first 1000 chars


def get_recent_emails(service, max_results=20):
    """Fetch recent emails from Gmail."""
    try:
        results = service.users().messages().list(userId='me', maxResults=max_results).execute()
        messages = results.get('messages', [])

        emails = []
        for msg in messages:
            try:
                email_data = service.users().messages().get(userId='me', id=msg['id']).execute()
                payload = email_data['payload']
                headers = payload.get('headers', [])

                sender = next((h['value'] for h in headers if h['name'].lower() == 'from'), 'Unknown')
                subject = next((h['value'] for h in headers if h['name'].lower() == 'subject'), 'No Subject')
                body = get_email_body(payload)

                emails.append({
                    'id': msg['id'],
                    'sender': sender,
                    'subject': subject,
                    'body': body
                })
            except Exception as e:
                print(f"Error fetching email {msg['id']}: {str(e)}")
                continue

        return emails
    except Exception as e:
        print(f"Error fetching emails: {str(e)}")
        return []


def get_account_email(service):
    """Get the email address of authenticated account."""
    try:
        profile = service.users().getProfile(userId='me').execute()
        return profile.get('emailAddress', 'Unknown')
    except Exception:
        return 'Unknown'


def get_stored_accounts():
    """
    Single-account version:
    If token.json exists, return the Gmail address; otherwise return [].
    """
    token_file = "data/tokens/token.json"
    if not os.path.exists(token_file):
        return []

    try:
        service = authenticate_gmail()
        email = get_account_email(service)
        return [email]
    except Exception:
        return []
