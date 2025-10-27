import os, requests
VT_KEY = os.getenv("VT_API_KEY")

def vt_lookup(ip_or_domain):
    headers = {"x-apikey": VT_KEY}
    url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip_or_domain}"
    r = requests.get(url, headers=headers)
    if r.status_code == 200:
        return r.json()
    return {"error": r.status_code, "message": r.text}
