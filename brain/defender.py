# brain/defender.py

import os
import logging

# ✅ Tambahan baru — buat folder otomatis
os.makedirs("data/logs", exist_ok=True)

logging.basicConfig(
    filename="data/logs/security.log",
    level=logging.INFO,
    format="%(asctime)s - DEFENDER - %(message)s"
)

class Defender:
    def __init__(self):
        self.suspicious_ext = [".exe", ".bat", ".scr", ".vbs", ".cmd"]

    def scan_files(self):
        suspicious_files = []
        for root, _, files in os.walk("./data"):
            for f in files:
                if any(f.lower().endswith(ext) for ext in self.suspicious_ext):
                    full_path = os.path.join(root, f)
                    suspicious_files.append(full_path)
                    logging.warning(f"File mencurigakan: {full_path}")
        return suspicious_files
