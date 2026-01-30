import csv
class Database:

    def __init__(self):
        self.users = {}
        self.history = {}

    # ---------- AUTH ----------
    def add_data(self, name, email, password):
        if email in self.users:
            return False
        self.users[email] = {
            "name": name,
            "password": password
        }
        self.history[email] = []
        return True

    def search(self, email, password):
        return email in self.users and self.users[email]["password"] == password

    # ---------- HISTORY ----------
    def save_history(self, email, task, text, result):
        self.history[email].append({
            "Task": task,
            "Input Text": text,
            "Result": result
        })

    def get_history(self, email):
        return self.history.get(email, [])

    def export_csv(self, email):
        data = self.get_history(email)
        if not data:
            return None

        filename = f"{email.replace('@','_')}_nlp_history.csv"

        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["Task", "Input Text", "Result"])
            writer.writeheader()
            writer.writerows(data)

        return filename
