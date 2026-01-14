# Gmail to Google Sheets Automation

**Author:** Munira Banu Abdul Jabbar Lmabuwale 
**Date:** 14-Jan-2026

## Project Overview

This Python automation system reads unread emails from your Gmail account and logs them into a Google Sheet automatically. Each email is added as a new row with the following fields:

| Column  | Description             |
| ------- | ----------------------- |
| From    | Sender email address    |
| Subject | Email subject           |
| Date    | Date & time received    |
| Content | Email body (plain text) |

The script ensures **no duplicate entries** and only appends **new emails since the last run**.

## High-Level Architecture Diagram

```
User
  |
  | (OAuth 2.0 Authorization)
  v
Python Script (main.py)
  |
  |---> Gmail API
  |       |-- Fetch unread emails
  |       |-- Mark emails as read
  |
  |---> Email Parser
  |       |-- Extract sender, subject, date, content
  |
  |---> Google Sheets API
          |-- Append email data as new rows
  |
Google Sheet
```

## Setup Instructions

1. **Create Google Cloud Project**

   * Go to [Google Cloud Console](https://console.cloud.google.com/)
   * Create a new project

2. **Enable APIs**

   * Gmail API
   * Google Sheets API

3. **Set up OAuth Consent Screen**

   * User type: External
   * Add your email as a test user
   * Scopes:

     * Gmail: `https://www.googleapis.com/auth/gmail.modify`
     * Sheets: `https://www.googleapis.com/auth/spreadsheets`

4. **Create OAuth Credentials**

   * Application type: Desktop App
   * Download `credentials.json`
   * Place it in the `credentials/` folder

5. **Install dependencies**

```bash
pip install -r requirements.txt
```

6. **Set Spreadsheet ID**

```python
# config.py
SPREADSHEET_ID = "YOUR_SHEET_ID"
```

7. **Run the script**

```bash
python src/main.py
```

## Authentication & OAuth Flow

* Uses **OAuth 2.0** with InstalledAppFlow
* On first run, a browser opens for Gmail & Sheets permissions
* Token is stored locally (`token.json`) for reuse
* Ensures secure access without exposing API keys

## Duplicate Prevention & State Persistence

* Emails already processed are stored in `state.json`
* On subsequent runs, emails whose IDs exist in `state.json` are skipped
* Prevents duplicates and ensures only new emails are appended

## Challenges Faced

* **Parsing email bodies:** Emails may have multiple parts (plain text, HTML)
  **Solution:** Extracted `text/plain` and safely decoded base64 content

* **Preventing duplicates:** Needed a reliable way to store processed email IDs
  **Solution:** Used `state.json` to persist IDs across runs

## Limitations

* Only reads **unread emails from Inbox**
* Does not fully process HTML emails
* State stored locally; not suitable for multi-user environments

## Proof of Execution

* `proof/inbox.png` – Gmail inbox with unread emails
* `proof/sheet.png` – Google Sheet populated with at least 5 rows
* `proof/oauth.png` – OAuth consent screen (email blurred)
* `proof/gmail-to-sheet demo.mp4` – video demonstration

> **Note:** For GitHub, the video file can be uploaded separately if too large (>100MB)



## Bonus Features Added

* Subject-based filtering (e.g., emails containing "Invoice")
* HTML → plain text conversion