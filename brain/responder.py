# brain/responder.py

import os
import shutil
import logging

logging.basicConfig(
    filename="data/logs/security.log",
    level=logging.INFO,
    format="%(asctime)s - RESPONDER - %(message)s"
)

class Responder:
    def __init__(self):
        self.quarantine_dir = "./quarantine"
        os.makedirs(self.quarantine_dir, exist_ok=True)

    def respond_to_threat(self, file_path):
        """Langkah reaksi otomatis terhadap ancaman"""
        try:
            dest = os.path.join(self.quarantine_dir, os.path.basename(file_path))
            shutil.move(file_path, dest)
            logging.info(f"🧱 File dikarantina: {file_path}")
            print(f"🧱 [Responder] File {file_path} telah dipindahkan ke karantina.")
        except Exception as e:
            logging.error(f"Gagal mengkarantina {file_path}: {e}")
            print(f"❌ [Responder] Gagal memindahkan {file_path}: {e}")
