import base64
from email.utils import parsedate_to_datetime
from bs4 import BeautifulSoup

MAX_CONTENT_LENGTH = 4000

def parse_email(msg):
    headers = msg["payload"]["headers"]

    data = {
        "from": "",
        "subject": "",
        "date": "",
        "content": ""
    }

    # Headers
    for h in headers:
        name = h["name"].lower()
        if name == "from":
            data["from"] = h["value"]
        elif name == "subject":
            data["subject"] = h["value"]
        elif name == "date":
            data["date"] = parsedate_to_datetime(h["value"]).isoformat()

    # Body
    payload = msg["payload"]

    def extract_body(parts):
        for part in parts:
            mime = part.get("mimeType", "")
            body_data = part.get("body", {}).get("data")

            if body_data and mime in ["text/plain", "text/html"]:
                decoded = base64.urlsafe_b64decode(body_data).decode("utf-8", errors="ignore")

                if mime == "text/html":
                    decoded = BeautifulSoup(decoded, "html.parser").get_text()

                return decoded

            if "parts" in part:
                result = extract_body(part["parts"])
                if result:
                    return result
        return ""

    data["content"] = extract_body(payload.get("parts", []))

    # Limit size
    if len(data["content"]) > MAX_CONTENT_LENGTH:
        data["content"] = data["content"][:MAX_CONTENT_LENGTH]

    return data
