# main.py – AI Guardian v0.4 Integration Core

import threading
import time
from brain.defender import Defender
from brain.responder import Responder

class AIGuardian:
    def __init__(self):
        self.defender = Defender()
        self.responder = Responder()

    def monitor_system(self):
        """Loop utama untuk mendeteksi dan merespons ancaman"""
        print("🧠 [Guardian] Sistem pertahanan AI aktif.")
        while True:
            threats = self.defender.scan_files()
            if threats:
                print(f"⚠️ [Guardian] {len(threats)} ancaman terdeteksi!")
                for t in threats:
                    print(f"   → {t}")
                    self.responder.respond_to_threat(t)
            else:
                print("✅ [Guardian] Tidak ada ancaman terdeteksi.")

            time.sleep(10)

    def run(self):
        """Menjalankan sistem Guardian dalam mode paralel"""
        print("🚀 Menjalankan AI Guardian v0.4...")
        main_thread = threading.Thread(target=self.monitor_system, daemon=True)
        main_thread.start()

        # Loop idle utama (bisa digunakan untuk fitur tambahan nanti)
        while True:
            time.sleep(1)


if __name__ == "__main__":
    guardian = AIGuardian()
    guardian.run()
