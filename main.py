import json
import os
import urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

WEBHOOK_URL = os.environ.get("DISCORD_WEBHOOK_URL")

if not WEBHOOK_URL:
    raise RuntimeError("Chybí DISCORD_WEBHOOK_URL v GitHub Secrets.")

now = datetime.now(ZoneInfo("Europe/Prague"))
report_type = os.environ.get("REPORT_TYPE", "test")

if report_type == "morning":
    title = "🌅 Dobré ráno, Brno!"
    description = (
        "Přejeme krásný den! Než vyrazíte, "
        "zkontrolujte aktuální dopravní informace."
    )
elif report_type == "evening":
    title = "🌙 Večerní přehled Brna"
    description = (
        "Přejeme krásný večer! Podívejte se na "
        "dopravní informace a plánované změny na zítřek."
    )
else:
    title = "🚌 Brno MHD Info – test"
    description = "Ahoj! Náš dopravní informační bot se připravuje."

message = {
    "username": "Brno MHD Info",
    "embeds": [{
        "title": title,
        "description": description,
        "color": 3447003,
        "fields": [
            {
                "name": "🚋 DPMB",
                "value": "https://www.dpmb.cz/",
                "inline": True
            },
            {
                "name": "📰 BMHD",
                "value": "https://www.bmhd.cz/aktuality/",
                "inline": True
            },
            {
                "name": "🗺️ IDS JMK",
                "value": "https://www.idsjmk.cz/",
                "inline": True
            }
        ],
        "footer": {
            "text": "Brno MHD Info • Automatický přehled"
        },
        "timestamp": now.isoformat()
    }]
}

data = json.dumps(message).encode("utf-8")
request = urllib.request.Request(
    WEBHOOK_URL,
    data=data,
    headers={"Content-Type": "application/json"},
    method="POST"
)

with urllib.request.urlopen(request, timeout=20) as response:
    if response.status not in (200, 204):
        raise RuntimeError("Discord zprávu nepřijal.")

print("Brno MHD Info: zpráva úspěšně odeslána.")
