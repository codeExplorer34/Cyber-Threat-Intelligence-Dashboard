import os, requests
AB_KEY = os.getenv("ABUSEIPDB_KEY")

def abuseip_lookup(ip):
    headers = {"Key": AB_KEY, "Accept": "application/json"}
    params = {"ipAddress": ip, "maxAgeInDays": 90}
    r = requests.get("https://api.abuseipdb.com/api/v2/check", headers=headers, params=params)
    if r.status_code == 200:
        return r.json()
    return {"error": r.status_code}
