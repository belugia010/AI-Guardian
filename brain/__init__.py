# modules/brain.py
import datetime

class GuardianBrain:
    def __init__(self):
        self.log_file = "logs/brain.log"

    def process(self, command):
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        response = f"[{now}] GuardianBrain menerima perintah: {command}"
        print(f"🧠 {response}")

        # Simpan ke log
        with open(self.log_file, "a") as f:
            f.write(response + "\n")
