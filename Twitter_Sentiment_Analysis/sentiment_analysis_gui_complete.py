import os
import re
import pickle
import tkinter as tk
from tkinter import messagebox

import pandas as pd
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
import nltk

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

nltk.download("stopwords", quiet=True)

MODEL_FILE = "sentiment_model.pkl"
VECTORIZER_FILE = "tfidf_vectorizer.pkl"
DATA_FILE = "data.csv"

stopword_set = set(stopwords.words("english"))
port_stem = PorterStemmer()

def stemming(content):
    content = re.sub('[^a-zA-Z]', ' ', str(content))
    content = content.lower().split()
    content = [port_stem.stem(word) for word in content if word not in stopword_set]
    return ' '.join(content)

def train_model():
    columns_names = ['target', 'ids', 'date', 'flag', 'user', 'text']

    twitter_data = pd.read_csv(
        DATA_FILE,
        names=columns_names,
        encoding='ISO-8859-1',
        header=None
    )

    twitter_data.replace({'target': {4: 1}}, inplace=True)
    twitter_data['text'] = twitter_data['text'].astype(str).fillna('')
    twitter_data['stemmed_content'] = twitter_data['text'].apply(stemming)

    x = twitter_data['stemmed_content'].values
    y = twitter_data['target'].values

    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, stratify=y, random_state=2
    )

    vectorizer = TfidfVectorizer()

    x_train = vectorizer.fit_transform(x_train)

    model = LogisticRegression(max_iter=1000)
    model.fit(x_train, y_train)

    pickle.dump(model, open(MODEL_FILE, 'wb'))
    pickle.dump(vectorizer, open(VECTORIZER_FILE, 'wb'))

    return model, vectorizer

def load_or_train():
    if os.path.exists(MODEL_FILE) and os.path.exists(VECTORIZER_FILE):
        model = pickle.load(open(MODEL_FILE, 'rb'))
        vectorizer = pickle.load(open(VECTORIZER_FILE, 'rb'))
        return model, vectorizer

    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(
            "data.csv not found. Place Sentiment140 dataset file in the same folder."
        )

    return train_model()

model, vectorizer = load_or_train()

def predict_sentiment():
    text = text_box.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Input Error", "Please enter text.")
        return

    processed = stemming(text)
    vector = vectorizer.transform([processed])
    prediction = model.predict(vector)

    if prediction[0] == 1:
        result_label.config(text="😊 Positive Sentiment", fg="green")
    else:
        result_label.config(text="☹ Negative Sentiment", fg="red")

root = tk.Tk()
root.title("Twitter Sentiment Analysis")
root.geometry("700x500")

title = tk.Label(
    root,
    text="Twitter Sentiment Analysis",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

label = tk.Label(root, text="Enter Tweet/Text")
label.pack()

text_box = tk.Text(root, width=80, height=10)
text_box.pack(pady=10)

predict_btn = tk.Button(
    root,
    text="Predict Sentiment",
    command=predict_sentiment
)
predict_btn.pack(pady=10)

result_label = tk.Label(
    root,
    text="Prediction Result",
    font=("Arial", 14, "bold")
)
result_label.pack(pady=20)

root.mainloop()
