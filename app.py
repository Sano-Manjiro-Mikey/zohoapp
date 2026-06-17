from flask import Flask, Response
import requests

app = Flask(__name__)

@app.route('/download')
def download():
    token = "1000.e1c7201172de5c63321e1d41f38a7901.4f925b5ec9cbcf0b6f5b9663a7d0fdbb"
    request_id = "170922000000045109"
    
    response = requests.get(
        f"https://sign.zoho.in/api/v1/requests/{request_id}/pdf",
        headers={"Authorization": f"Zoho-oauthtoken {token}"}
    )
    
    return Response(
        response.content,
        headers={
            "Content-Disposition": "attachment; filename=GallyReport_signed.pdf",
            "Content-Type": "application/pdf"
        }
    )