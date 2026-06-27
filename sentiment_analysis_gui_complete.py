
import os
import re
import pickle
import tkinter as tk
from tkinter import messagebox

import pandas as pd
import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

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
    x_test = vectorizer.transform(x_test)

    model = LogisticRegression(max_iter=1000)
    model.fit(x_train, y_train)

    predictions = model.predict(x_test)
    accuracy = accuracy_score(y_test, predictions)

    pickle.dump(model, open(MODEL_FILE, 'wb'))
    pickle.dump(vectorizer, open(VECTORIZER_FILE, 'wb'))

    return model, vectorizer, accuracy


def load_or_train():
    if os.path.exists(MODEL_FILE) and os.path.exists(VECTORIZER_FILE):
        model = pickle.load(open(MODEL_FILE, 'rb'))
        vectorizer = pickle.load(open(VECTORIZER_FILE, 'rb'))
        return model, vectorizer

    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(
            "data.csv not found. Place Sentiment140 dataset file in the same folder."
        )

    model, vectorizer, _ = train_model()
    return model, vectorizer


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


def clear_text():
    text_box.delete("1.0", tk.END)
    result_label.config(text="Prediction Result", fg="black")


def train_model_gui():
    global model, vectorizer

    try:
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, "Training started...\n")
        root.update()

        model, vectorizer, accuracy = train_model()

        output_box.insert(tk.END, "Model trained successfully.\n")
        output_box.insert(tk.END, f"Accuracy: {accuracy:.4f}\n")
        output_box.insert(tk.END, f"Model saved: {MODEL_FILE}\n")
        output_box.insert(tk.END, f"Vectorizer saved: {VECTORIZER_FILE}\n")

        messagebox.showinfo(
            "Success",
            f"Training completed.\nAccuracy: {accuracy:.4f}"
        )

    except Exception as e:
        output_box.insert(tk.END, f"Error: {str(e)}\n")
        messagebox.showerror("Training Error", str(e))


root = tk.Tk()
root.title("Twitter Sentiment Analysis")
root.geometry("800x650")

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

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

predict_btn = tk.Button(
    button_frame,
    text="Predict Sentiment",
    command=predict_sentiment,
    width=20,
    bg="lightgreen"
)
predict_btn.grid(row=0, column=0, padx=5)

clear_btn = tk.Button(
    button_frame,
    text="Clear",
    command=clear_text,
    width=20,
    bg="lightcoral"
)
clear_btn.grid(row=0, column=1, padx=5)

train_btn = tk.Button(
    button_frame,
    text="Train Model",
    command=train_model_gui,
    width=20,
    bg="lightblue"
)
train_btn.grid(row=0, column=2, padx=5)

result_label = tk.Label(
    root,
    text="Prediction Result",
    font=("Arial", 14, "bold")
)
result_label.pack(pady=20)

output_title = tk.Label(
    root,
    text="Training Output",
    font=("Arial", 12, "bold")
)
output_title.pack()

output_box = tk.Text(
    root,
    width=90,
    height=12
)
output_box.pack(pady=10)

root.mainloop()
