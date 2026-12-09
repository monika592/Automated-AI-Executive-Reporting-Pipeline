import os
import base64
import requests

def send_report_email(html_summary, chart_path):
    api_key = os.environ.get("RESEND_API_KEY")
    sender_email = "onboarding@resend.dev"
    recipient_email = os.environ.get("RECIPIENT_EMAIL")

    with open(chart_path, "rb") as img_file:
        encoded_chart = base64.b64encode(img_file.read()).decode("utf-8")

    url = "https://api." + "resend.com" + "/emails"


    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "from": f"AI Data Analyst <{sender_email}>",
        "to": [recipient_email],
        "subject": "Weekly Executive Performance Briefing",
        "html": f"""
        <html>
          <body style="font-family: Arial, sans-serif; color: #333; line-height: 1.6;">
            {html_summary}
            <p style="color: #666; font-size: 13px; margin-top: 20px;">
              <em>See attached chart for the week-over-week category revenue breakdown.</em>
            </p>
          </body>
        </html>
        """,
        "attachments": [
            {
                "filename": "weekly_performance_chart.png",
                "content": encoded_chart
            }
        ]
    }

    response = requests.post(url, json=payload, headers=headers)
    if response.status_code not in (200, 201, 202):
        raise Exception(f"Resend API Error ({response.status_code}): {response.text}")
