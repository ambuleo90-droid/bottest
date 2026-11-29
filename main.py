import sys
import time
import threading
from datetime import datetime

stop_event = threading.Event()

def listen_stdin():
    """Legge comandi inviati dalla barra input della console web."""
    while not stop_event.is_set():
        line = sys.stdin.readline()
        if not line:
            time.sleep(0.2)
            continue
        cmd = line.strip()
        if not cmd:
            continue
        if cmd.lower() in ("exit", "quit", "stop"):
            print(f"[CMD] Ricevuto '{cmd}'. Chiusura pulita del bot di prova...", flush=True)
            stop_event.set()
            break
        elif cmd.lower() == "ping":
            print("[CMD] Pong! Il processo risponde correttamente.", flush=True)
        elif cmd.lower() == "status":
            print(f"[CMD] Online alle {datetime.now().strftime('%H:%M:%S')} | Python {sys.version.split()[0]}", flush=True)
        else:
            print(f"[CMD] Eco comando ricevuto: {cmd}", flush=True)

def main():
    print("=== Bot di prova avviato con successo! ===", flush=True)
    print("Comandi disponibili in console: ping | status | stop | qualsiasi testo", flush=True)

    t = threading.Thread(target=listen_stdin, daemon=True)
    t.start()

    tick = 0
    while not stop_event.is_set():
        tick += 1
        now = datetime.now().strftime("%H:%M:%S")
        print(f"[{now}] Heartbeat #{tick} - Il bot è attivo 24/7...", flush=True)
        stop_event.wait(5)

    print("=== Bot di prova terminato ===", flush=True)

if __name__ == "__main__":
    main()
