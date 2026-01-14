import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import json
from gmail_service import get_gmail_service
from email_parser import parse_email
from sheets_service import append_to_sheet, get_sheets_service
from config import SPREADSHEET_ID, STATE_FILE


def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            return json.load(f)
    return []


def save_state(ids):
    with open(STATE_FILE, "w") as f:
        json.dump(ids, f)


def main():
    # Gmail service + credentials
    gmail, creds = get_gmail_service()

    sheets = get_sheets_service(creds)

    processed_ids = load_state()

    # Fetch unread inbox emails
    results = gmail.users().messages().list(
        userId="me",
        labelIds=["INBOX", "UNREAD"]
    ).execute()

    messages = results.get("messages", [])
    new_ids = []

    for msg_meta in messages:
        msg_id = msg_meta["id"]

        # Prevent duplicates
        if msg_id in processed_ids:
            continue

        # Get full message
        msg = gmail.users().messages().get(
            userId="me",
            id=msg_id,
            format="full"
        ).execute()

        data = parse_email(msg)

        append_to_sheet(
            sheets,
            SPREADSHEET_ID,
            [
                data["from"],
                data["subject"],
                data["date"],
                data["content"]
            ]
        )

        # Mark email as read
        gmail.users().messages().modify(
            userId="me",
            id=msg_id,
            body={"removeLabelIds": ["UNREAD"]}
        ).execute()

        new_ids.append(msg_id)

    # Save processed message IDs
    save_state(processed_ids + new_ids)


if __name__ == "__main__":
    main()
