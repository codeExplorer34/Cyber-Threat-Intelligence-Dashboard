from flask import Flask, render_template, request
from cti.vt_client import vt_lookup
from cti.abuseip_client import abuseip_lookup
from cti.db import save_result, get_history
from dotenv import load_dotenv
import os, re

load_dotenv()
app = Flask(__name__)

def is_ip(value):
    return re.match(r"^\d{1,3}(\.\d{1,3}){3}$", value)

def calculate_stats(history):
    safe = sum(1 for item in history if item[1] < 30)
    warning = sum(1 for item in history if 30 <= item[1] < 70)
    critical = sum(1 for item in history if item[1] >= 70)
    return safe, warning, critical

@app.route("/")
def index():
    history = get_history()  # Get history from database
    safe_count, warning_count, critical_count = calculate_stats(history)
    return render_template("index.html", 
                         history=history,
                         safe_count=safe_count,
                         warning_count=warning_count,
                         critical_count=critical_count)

@app.route("/scan", methods=["POST"])
def scan():
    value = request.form.get("target")
    vt_data = vt_lookup(value)
    abuse_data = abuseip_lookup(value) if is_ip(value) else None
    
    # Calculate risk score
    score = 0
    if vt_data and "data" in vt_data:
        score += vt_data["data"]["attributes"]["last_analysis_stats"]["malicious"] * 10  # Weight malicious count
    
    if abuse_data and "data" in abuse_data:
        score += abuse_data["data"]["abuseConfidenceScore"]  # Already 0-100 scale
    
    # Normalize score to 0-100 range
    score = min(100, score)
    
    save_result(value, score)
    return render_template("result.html", 
                         value=value, 
                         vt=vt_data, 
                         abuse=abuse_data, 
                         score=score)

if __name__ == "__main__":
    app.run(debug=True)