import requests

API_URL = "https://api0utmail-test-email.vercel.app"

def _post(endpoint, payload):
    try:
        res = requests.post(
            f"{API_URL}{endpoint}",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        return res.json()
    except Exception as e:
        return {"success": False, "error": str(e)}

def send(api_key, token, to, subject, text):
    return _post("/send", {
        "api_key": api_key,
        "google_token": token,
        "to": to,
        "subject": subject,
        "text": text
    })

def send_html(api_key, token, to, subject, html):
    return _post("/sendHtml", {
        "api_key": api_key,
        "google_token": token,
        "to": to,
        "subject": subject,
        "html": html
    })

def read(api_key, token, limit=10):
    return _post("/read", {
        "api_key": api_key,
        "google_token": token,
        "limit": limit
    })