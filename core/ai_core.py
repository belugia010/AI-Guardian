import json
import datetime

class AIGuardian:
    def __init__(self, config_path):
        with open(config_path, 'r') as f:
            self.config = json.load(f)
        self.name = self.config["ai_name"]
        self.log_file = self.config["log_file"]

    def log(self, message):
        timestamp = datetime.datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
        with open(self.log_file, "a") as f:
            f.write(f"{timestamp} {message}\n")

    def respond(self, command):
        response = f"{self.name} menerima perintah: '{command}'"
        self.log(response)
        return f"✅ {response} - Aksi telah dicatat."
