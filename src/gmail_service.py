import os
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from config import SCOPES

TOKEN_PATH = "credentials/token.json"
CREDENTIALS_PATH = "credentials/credentials.json"


def get_gmail_service():
    creds = None

    # Load existing token
    if os.path.exists(TOKEN_PATH):
        creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_PATH,
                SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save token
        os.makedirs("credentials", exist_ok=True)
        with open(TOKEN_PATH, "w") as token:
            token.write(creds.to_json())

    # creds is a Credentials OBJECT
    service = build("gmail", "v1", credentials=creds)

    return service, creds
