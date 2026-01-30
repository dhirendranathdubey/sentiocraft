from tkinter import *
from tkinter import messagebox
from mydb import Database
from myapi import API
  
class NLPApp:

    def __init__(self):
        self.db = Database()
        self.api = API()
        self.current_user = None

        self.root = Tk()
        self.root.title("SentioCraft")
        self.root.geometry("380x550")
        self.root.configure(bg="#34495E")

        self.login_gui()
        self.root.mainloop()

    # ---------- CLEAR ----------
    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # ---------- LOGIN ----------
    def login_gui(self):
        self.clear()
        self.current_user = None

        Label(self.root, text="Login", bg="#34495E", fg="white",
              font=("Verdana", 24, "bold")).pack(pady=25)

        Label(self.root, text="Email", bg="#34495E", fg="white").pack(anchor="w", padx=40)
        self.email = Entry(self.root, width=35)
        self.email.pack(pady=5)
        self.email.focus()

        Label(self.root, text="Password", bg="#34495E", fg="white").pack(anchor="w", padx=40)
        self.password = Entry(self.root, width=35, show="*")
        self.password.pack(pady=5)

        Button(self.root, text="Login", width=25, height=2,
               command=self.login).pack(pady=15)

        Button(self.root, text="New user? Register here",
               bg="#34495E", fg="white", bd=0,
               command=self.register_gui).pack()

    # ---------- REGISTER ----------
    def register_gui(self):
        self.clear()

        Label(self.root, text="Create Account", bg="#34495E", fg="white",
              font=("Verdana", 22, "bold")).pack(pady=25)

        Label(self.root, text="Full Name", bg="#34495E", fg="white").pack(anchor="w", padx=40)
        self.name = Entry(self.root, width=35)
        self.name.pack(pady=5)

        Label(self.root, text="Email", bg="#34495E", fg="white").pack(anchor="w", padx=40)
        self.email = Entry(self.root, width=35)
        self.email.pack(pady=5)

        Label(self.root, text="Password", bg="#34495E", fg="white").pack(anchor="w", padx=40)
        self.password = Entry(self.root, width=35, show="*")
        self.password.pack(pady=5)

        Button(self.root, text="Register", width=25, height=2,
               command=self.register).pack(pady=15)

        Button(self.root, text="Back to Login",
               bg="#34495E", fg="white", bd=0,
               command=self.login_gui).pack()

    # ---------- HOME ----------
    def home_gui(self):
        self.clear()

        Label(self.root, text="Dashboard", bg="#34495E", fg="white",
              font=("Verdana", 22, "bold")).pack(pady=20)

        Button(self.root, text="Sentiment Analysis", width=30,
               command=self.sentiment_gui).pack(pady=5)

        Button(self.root, text="Named Entity Recognition", width=30,
               command=self.ner_gui).pack(pady=5)

        Button(self.root, text="Emotion Analysis", width=30,
               command=self.emotion_gui).pack(pady=5)

        Button(self.root, text="View History", width=30,
               command=self.history_gui).pack(pady=5)

        Button(self.root, text="Logout",
               command=self.login_gui).pack(pady=15)

    # ---------- NLP COMMON ----------
    def analysis_gui(self, title, action):
        self.clear()

        Label(self.root, text=title, bg="#34495E", fg="white",
              font=("Verdana", 20, "bold")).pack(pady=20)

        self.text = Entry(self.root, width=40)
        self.text.pack(pady=10)

        Button(self.root, text="Analyze", command=action).pack()

        self.result = Label(self.root, text="", bg="#34495E",
                            fg="white", wraplength=330)
        self.result.pack(pady=15)

        Button(self.root, text="Back",
               command=self.home_gui).pack()

    # ---------- NLP ----------
    def sentiment_gui(self):
        self.analysis_gui("Sentiment Analysis", self.do_sentiment)

    def ner_gui(self):
        self.analysis_gui("Named Entity Recognition", self.do_ner)

    def emotion_gui(self):
        self.analysis_gui("Emotion Analysis", self.do_emotion)

    def do_sentiment(self):
        text = self.text.get().strip()
        if not text:
            messagebox.showerror("Error", "Enter text")
            return

        result = self.api.sentiment_analysis(text)
        self.result.config(text=result)
        self.db.save_history(self.current_user, "Sentiment", text, result)

    def do_ner(self):
        text = self.text.get().strip()
        if not text:
            messagebox.showerror("Error", "Enter text")
            return

        result = "\n".join(self.api.ner(text)) or "No entities found"
        self.result.config(text=result)
        self.db.save_history(self.current_user, "NER", text, result)

    def do_emotion(self):
        text = self.text.get().strip()
        if not text:
            messagebox.showerror("Error", "Enter text")
            return

        result = ", ".join(self.api.emotion_analysis(text))
        self.result.config(text=result)
        self.db.save_history(self.current_user, "Emotion", text, result)

    # ---------- HISTORY ----------
    def history_gui(self):
        self.clear()

        Label(self.root, text="History", bg="#34495E", fg="white",
              font=("Verdana", 20, "bold")).pack(pady=10)

        box = Text(self.root, width=45, height=18)
        box.pack()

        for h in self.db.get_history(self.current_user):
            box.insert(END,
                f"{h['Task']}\nInput: {h['Input Text']}\nResult: {h['Result']}\n\n"
            )

        box.config(state=DISABLED)

        Button(self.root, text="Export CSV",
               command=self.export_csv).pack(pady=5)

        Button(self.root, text="Back",
               command=self.home_gui).pack(pady=5)

    def export_csv(self):
        file = self.db.export_csv(self.current_user)
        if file:
            messagebox.showinfo("Success", f"Exported as {file}")
        else:
            messagebox.showwarning("Empty", "No history to export")

    # ---------- AUTH ----------
    def login(self):
        email = self.email.get().strip()
        password = self.password.get().strip()

        if not email or not password:
            messagebox.showerror("Error", "All fields required")
            return

        if self.db.search(email, password):
            self.current_user = email
            self.home_gui()
        else:
            messagebox.showerror("Error", "Invalid credentials")

    def register(self):
        name = self.name.get().strip()
        email = self.email.get().strip()
        password = self.password.get().strip()

        if not name or not email or not password:
            messagebox.showerror("Error", "All fields required")
            return

        if len(password) < 6:
            messagebox.showerror("Error", "Password must be 6+ characters")
            return

        if self.db.add_data(name, email, password):
            messagebox.showinfo("Success", "Account created")
            self.login_gui()
        else:
            messagebox.showerror("Error", "Email already exists")


# ---------- RUN ----------
NLPApp()
#“SentioCraft is a Python-based NLP application that performs sentiment analysis,
# named entity recognition, emotion detection, and maint  ains per-user analytical history with export capabilities.”