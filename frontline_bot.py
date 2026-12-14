import json, os, urllib.request
from datetime import datetime, timezone

# Un giorno noto di Secure: 5 ottobre 2026, ore 15:00 UTC. Si ripete ogni 8 giorni.
RIFERIMENTO = datetime(2026, 10, 5, 15, tzinfo=timezone.utc)
CICLO = 8

def secure_attiva(adesso):
    return (adesso - RIFERIMENTO).days % CICLO == 0

if __name__ == "__main__":
    if secure_attiva(datetime.now(timezone.utc)):
        richiesta = urllib.request.Request(
            os.environ["DISCORD_WEBHOOK"],
            data=json.dumps({"content": "Oggi la Frontline è la merda!"}).encode(),
            headers={"Content-Type": "application/json", "User-Agent": "frontline-bot"},
        )
        urllib.request.urlopen(richiesta)
