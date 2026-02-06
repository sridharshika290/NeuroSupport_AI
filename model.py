import pandas as pd
import re
import spacy
import nltk
from textblob import TextBlob
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

nlp = spacy.load("en_core_web_sm")
stop_words = set(stopwords.words("english"))

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-zA-Z ]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def correct_spelling(text):
    return str(TextBlob(text).correct())

def preprocess(text):
    doc = nlp(text)
    tokens = []

    for token in doc:
        if token.text not in stop_words:
            tokens.append(token.lemma_)

    return " ".join(tokens)

def extract_entities(text):
    doc = nlp(text)
    entities = []

    for ent in doc.ents:
        entities.append(ent.text + " (" + ent.label_ + ")")

    return ", ".join(entities)

def get_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity

    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

def detect_urgency(text):
    urgent_words = ["refund","immediately","urgent","asap","hacked","fraud","error","failed","worst"]

    score = 0
    for word in urgent_words:
        if word in text.lower():
            score += 1

    if score >= 2:
        return "High"
    elif score == 1:
        return "Medium"
    else:
        return "Low"

def train_classifier(texts):
    labels = []

    for t in texts:
        t = t.lower()
        if "refund" in t or "payment" in t:
            labels.append("Billing")
        elif "error" in t or "crash" in t or "bug" in t:
            labels.append("Technical")
        elif "login" in t or "account" in t:
            labels.append("Account")
        else:
            labels.append("General")

    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(texts)

    model = MultinomialNB()
    model.fit(X, labels)

    return model, vectorizer

def process_tickets(df):

    df["cleaned"] = df["text"].apply(clean_text)
    df["corrected"] = df["cleaned"].apply(correct_spelling)
    df["processed"] = df["corrected"].apply(preprocess)
    df["entities"] = df["text"].apply(extract_entities)
    df["sentiment"] = df["text"].apply(get_sentiment)
    df["urgency"] = df["text"].apply(detect_urgency)
    df["ai_reply"] = df["text"].apply(generate_reply)
    df["escalation_risk"]=df["text"].apply(escalation_risk)
    

    model, vectorizer = train_classifier(df["processed"])

    X = vectorizer.transform(df["processed"])
    df["category"] = model.predict(X)

    return df


def generate_reply(text):

    text=text.lower()

    if "refund" in text:
        return "We are sorry for the inconvenience. Your refund request has been initiated and will be processed shortly."

    elif "payment" in text:
        return "We regret the payment issue. Our billing team is checking this and will resolve it quickly."

    elif "hacked" in text or "fraud" in text:
        return "Your security is our priority. We have escalated this issue to our security team immediately."

    elif "crash" in text or "bug" in text:
        return "Our technical team is working on this issue. Thank you for your patience."

    elif "login" in text:
        return "Please try resetting your password. If issue persists, we are here to help."

    else:
        return "Thank you for contacting support. We are looking into your issue and will respond shortly."
    

def escalation_risk(text):

    danger_words=["legal","court","sue","fraud","hacked","worst","angry","complaint"]

    score=0
    for w in danger_words:
        if w in text.lower():
            score+=1

    if score>=2:
        return "High Risk"
    elif score==1:
        return "Medium Risk"
    else:
        return "Low Risk"

