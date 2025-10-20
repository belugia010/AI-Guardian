# modules/detector.py
import os, time, hashlib

class RealTimeDetector:
    def __init__(self, path_to_watch="data/", interval=2):
        self.path = path_to_watch
        self.interval = interval
        self.files_snapshot = self.snapshot()

    def snapshot(self):
        """Ambil daftar file + hash-nya"""
        snapshot = {}
        for root, _, files in os.walk(self.path):
            for f in files:
                full_path = os.path.join(root, f)
                try:
                    with open(full_path, 'rb') as file:
                        data = file.read()
                    snapshot[full_path] = hashlib.sha256(data).hexdigest()
                except:
                    pass
        return snapshot

    def detect_changes(self):
        """Bandingkan snapshot lama dan baru"""
        new_snapshot = self.snapshot()
        alerts = []

        for path, hash_value in new_snapshot.items():
            if path not in self.files_snapshot:
                alerts.append(f"🟡 File baru terdeteksi: {path}")
            elif self.files_snapshot[path] != hash_value:
                alerts.append(f"🔴 File berubah: {path}")

        for path in list(self.files_snapshot.keys()):
            if path not in new_snapshot:
                alerts.append(f"⚫ File dihapus: {path}")

        self.files_snapshot = new_snapshot
        return alerts

    def run(self):
        print("👁️ Guardian sedang memantau direktori...")
        while True:
            alerts = self.detect_changes()
            for alert in alerts:
                print(alert)
            time.sleep(self.interval)
