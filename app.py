from flask import Flask, Response
import requests

app = Flask(__name__)

CLIENT_ID = "1000.2C8ZX0GWGDPEDYBTOESNRGJMOQYP6S"
CLIENT_SECRET = "47f2f6b440187e67c783ad6b5c1f5f49b649fd5f64"
REFRESH_TOKEN = "REFRESH_TOKEN = "1000.134b1b906bee7e9673df72737260452a.2dbc9d6b1e0bf966eb5dad09096c0ffd""
REQUEST_ID = "170922000000045109"

def get_access_token():
    response = requests.post(
        "https://accounts.zoho.in/oauth/v2/token",
        data={
            "grant_type": "refresh_token",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "refresh_token": REFRESH_TOKEN
        }
    )
    return response.json()["access_token"]

@app.route('/download')
def download():
    token = get_access_token()
    
    response = requests.get(
        f"https://sign.zoho.in/api/v1/requests/{REQUEST_ID}/pdf",
        headers={"Authorization": f"Zoho-oauthtoken {token}"}
    )
    
    return Response(
        response.content,
        headers={
            "Content-Disposition": "attachment; filename=GallyReport_signed.pdf",
            "Content-Type": "application/pdf"
        }
    )
