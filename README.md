# 🧠 SentioCraft

**SentioCraft** is a Python-based NLP desktop application built using **Tkinter**.
It allows users to analyze text for **sentiment**, **named entities**, and **emotions**, while maintaining **user-wise analysis history** with **CSV export** support.

---

## 🚀 Features

- 🔐 **User Authentication**
  - Login & Registration with Name, Email, Password
  - Separate session for each user

- 😊 **Sentiment Analysis**
  - Positive / Negative / Neutral classification
  - Polarity score using TextBlob

- 🏷️ **Named Entity Recognition (NER)**
  - Detects Person, Organization, Location, etc.
  - Implemented using spaCy

- 😄 **Emotion Detection**
  - Joy, Anger, Sadness, Fear, Neutral
  - Rule-based fast detection

- 📜 **User History**
  - Stores NLP results per user
  - View history inside the application

- 📁 **CSV Export**
  - Export user NLP history as CSV

- 🖥️ **Desktop GUI**
  - Clean and simple Tkinter interface

---

## 🛠️ Tech Stack

- **Language:** Python 3.10+
- **GUI:** Tkinter
- **NLP Libraries:** spaCy, TextBlob
- **Data Storage:** In-memory (Dictionary)
- **Export Format:** CSV
- **Environment:** Virtual Environment (`.venv`)

---

## 📂 Project Structure

```
SentioCraft/
│
├── main.py        # GUI & application logic
├── myapi.py       # NLP processing (Sentiment, NER, Emotion)
├── mydb.py        # User data, history & CSV export
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup (Windows)

### 1️⃣ Create Virtual Environment
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Download spaCy Model
```bash
python -m spacy download en_core_web_sm
```

### 4️⃣ Run the Application
```bash
python main.py
```

---

## 📦 requirements.txt

```
spacy
textblob
```

---

## 🧪 Sample Inputs

### Sentiment Analysis
```
I love this application, it is amazing!
```

### Named Entity Recognition
```
Steve Jobs founded Apple in California
```

### Emotion Detection
```
I am very happy and excited today
```

---

## 💼 Resume Description

> **SentioCraft** is a Python-based NLP desktop application that performs sentiment analysis, named entity recognition, and emotion detection using spaCy and TextBlob. The application includes user authentication, per-user history tracking, and CSV export functionality, implemented with a Tkinter GUI.

---

## 🔮 Future Enhancements

- SQLite database integration
- Password hashing for security
- ML-based emotion classification
- Web version using Flask / Streamlit
- Sentiment visualization charts

---

## 👨‍💻 Author

**Dhirendra Nath Dubey**  
Python | NLP | GUI Development

---

⭐ If you like this project, please give it a star on GitHub!
