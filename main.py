import time
import requests

NTFY_TOPIC = "starac-pause-csa-28dec"

def send_notification(title, message):
    try:
        requests.post(
            f"https://ntfy.sh/{NTFY_TOPIC}",
            data=message.encode("utf-8"),
            headers={"Title": title, "Priority": "4", "Tags": "tv"},
            timeout=10
        )
        print(f"Notification envoyée : {title}")
    except Exception as e:
        print("Erreur :", e)

print("Bot Star Academy démarré")
send_notification("Bot démarré", "Surveillance activée")

while True:
    time.sleep(60)
