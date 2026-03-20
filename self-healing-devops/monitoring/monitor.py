import requests
import subprocess
import time

URL = "http://localhost:5000"

SLACK_WEBHOOK = "https://hooks.slack.com/services/XXXX/XXX/XXX"

def send_slack(msg):
    payload = {"text": msg}
    requests.post(SLACK_WEBHOOK, json=payload)

while True:

    try:
        r = requests.get(URL, timeout=3)

        if r.status_code == 200:
            print("Service healthy")

    except:
        print("Service crashed")

        subprocess.run(["docker","restart","flask-service"])

        send_slack("⚠️ Service crashed and restarted automatically")

    time.sleep(10)