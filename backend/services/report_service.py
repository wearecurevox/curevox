import os
from weasyprint import HTML
from datetime import datetime

REPORT_DIR = os.path.join(os.path.dirname(__file__), "..", "reports")
os.makedirs(REPORT_DIR, exist_ok=True)

def generate_pdf_report(user_id, report_data):
    # simple html template
    html = f"""
    <html>
      <body>
        <h1>Report for user {user_id}</h1>
        <pre>{report_data}</pre>
        <p>Generated: {datetime.utcnow().isoformat()} UTC</p>
      </body>
    </html>
    """
    fname = f"report_{user_id}_{int(datetime.utcnow().timestamp())}.pdf"
    out = os.path.join(REPORT_DIR, fname)
    HTML(string=html).write_pdf(out)
    return fname
