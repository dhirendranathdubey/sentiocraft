import spacy
from textblob import TextBlob


class API:

    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")

    # ---------- SENTIMENT ----------
    def sentiment_analysis(self, text):
        polarity = TextBlob(text).sentiment.polarity

        if polarity > 0:
            sentiment = "Positive"
        elif polarity < 0:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        return f"{sentiment} (polarity={round(polarity, 2)})"

    # ---------- NER ----------
    def ner(self, text):
        doc = self.nlp(text)
        return [f"{ent.text} → {ent.label_}" for ent in doc.ents]

    # ---------- EMOTION ----------
    def emotion_analysis(self, text):
        text = text.lower()
        emotions = {
            "Joy": ["happy", "love", "great"],
            "Anger": ["angry", "hate"],
            "Sadness": ["sad", "cry"],
            "Fear": ["fear", "scared"]
        }

        found = [emo for emo, words in emotions.items() if any(w in text for w in words)]
        return found if found else ["Neutral"]
