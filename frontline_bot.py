import json, os, urllib.request
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

# Un giorno noto di Secure: 5 ottobre 2026, ore 15:00 UTC. Si ripete ogni 8 giorni.
RIFERIMENTO = datetime(2026, 10, 5, 15, tzinfo=timezone.utc)
CICLO = 8

def sono_le_19_italiane(adesso):
    # Gestisce da solo ora legale e ora solare
    return adesso.astimezone(ZoneInfo("Europe/Rome")).hour == 19

def secure_attiva(adesso):
    return (adesso - RIFERIMENTO).days % CICLO == 0

if __name__ == "__main__":
    prova = os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch"  # avvio con "Run workflow"
    ora = datetime.now(timezone.utc)
    if prova or (sono_le_19_italiane(ora) and secure_attiva(ora)):
        testo = "Oggi la Frontline è Borderland Ruins (Secure)!"
        if prova:
            testo = "Messaggio di prova: il bot funziona."
        richiesta = urllib.request.Request(
            os.environ["DISCORD_WEBHOOK"],
            data=json.dumps({"content": testo}).encode(),
            headers={"Content-Type": "application/json", "User-Agent": "frontline-bot"},
        )
        urllib.request.urlopen(richiesta)
