#!/usr/bin/env python3

import requests
import json
from datetime import datetime

WEBSITES = [
    "https://google.com",
    "https://github.com",
    "https://your-app.com"
]

def check_website(url):
    try:
        response = requests.get(url, timeout=5)  # <--- yahan 'url' karo, 'ur;,' nahi
        if response.status_code == 200:
            return {"url": url, "status": "UP", "response_time": response.elapsed.total_seconds()}
        else:
            return {"url": url, "status": "DOWN", "status_code": response.status_code}
    except requests.exceptions.RequestException as e:
        return {"url": url, "status": "UNREACHABLE", "error": str(e)}

if __name__ == "__main__":
    print(f"Website Health Check — {datetime.now()}")
    print("=" * 50)

    results = []
    for site in WEBSITES:
        result = check_website(site)
        results.append(result)
        status_icon = "✅" if result["status"] == "UP" else "❌"
        print(f"{status_icon} {result['url']}: {result['status']}")

    with open("health_report.json", "w") as f:  # <--- yahan 'w' small karo
        json.dump(results, f, indent=2)
    print("\nReport saved to health_report.json")
