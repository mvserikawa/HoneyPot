import json
from datetime import datetime
from threading import Lock
from pathlib import Path

log_lock = Lock() # Garante que apenas uma thread possa escrever no arquivo de log por vez

LOG_DIR = Path(__file__).resolve().parent.parent / "logs" # Diretório para armazenar os logs
LOG_DIR.mkdir(parents=True, exist_ok=True) # Cria o diretório se não existir

LOG_FILE = LOG_DIR / "events.jsonl"


def log_event(event_type, event_data): # cria uma entrada de log 
    log_entry = {
        "timestamp":datetime.now().astimezone().isoformat(),
        "event_type": event_type,
        "event_data": event_data  
    }
    
    with log_lock:
        with open(LOG_FILE, "a", encoding="utf-8") as log_file: 
            log_file.write(json.dumps(log_entry) + "\n")
        
    