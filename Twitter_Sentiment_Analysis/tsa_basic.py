# ====================================================================
# Sentiment Analysis Mini Project
#
# Video Tutorial: https://youtu.be/4YGkfAd2iXM?si=xUXxPFjfjFKy1XYR
# Kaggle dataset: https://www.kaggle.com/datasets/kazanova/sentiment140/data
# ====================================================================

import numpy as np
import pandas as pd
import re
import os
import pickle
import matplotlib.pyplot as plt
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Download stopwords.
# Stopwords are words that are very common but carry
# little meaning in text analysis.
import nltk
nltk.download("stopwords")
stopword_set = set(stopwords.words('english'))
# print(stopword_set)

# Load data from csv file to pandas dataFrame.
""" columns_names = ['target', 'ids', 'date', 'flag', 'user', 'text']
twitter_data = pd.read_csv(
    'data.csv', names=columns_names, encoding='ISO-8859-1', header=None) """

# Show the first 5 rows in the dataset.
# print(twitter_data.head())

# Count rows and columns in the dataset.
# print(twitter_data.shape)

# Count the number of missing values in dataset.
# twitter_data.isnull().sum()

# Check the distribution of "target" column.
# print(twitter_data['target'].value_counts())

""" # Convert target "4" to "1".
# 0 - Negative tweet
# 1 - Positive tweet
twitter_data.replace({'target': {4: 1}}, inplace=True)
print(twitter_data['target'].value_counts()) """

# Refer: https://drive.google.com/file/d/1CSCyxA73tWpiRvepc3EqSaJ56gAVlLCh/view?usp=sharing
# Stemming is the process of reducing a word to its root word.
# Example - playing, played, plays are reduced to their
# root word "play".

# Porter Stemmer used for stemming.
port_stem = PorterStemmer()


def stemming(content):
    content = re.sub('[^a-zA-Z]', ' ', str(content))
    content = content.lower().split()
    content = [port_stem.stem(word)
               for word in content if word not in stopword_set]
    return ' '.join(content)


# Column names
columns_names = ['target', 'ids', 'date', 'flag', 'user', 'text']

# Refer: https://drive.google.com/file/d/13779-w7of-BO_Be1wymtUSK13qWHg5P4/view?usp=sharing
# Path to processed pickle file.
processed_file = "processed_data.pkl"

""" 
Load raw or processed dataset.

Convert target "4" to "1".
   0 -> Negative tweet
   1 -> Positive tweet 
"""
if os.path.exists(processed_file):
    twitter_data = pd.read_pickle(processed_file)
    print("Loaded processed data from Pickle.")
else:
    twitter_data = pd.read_csv(
        'data.csv', names=columns_names, encoding='ISO-8859-1', header=None)
    twitter_data.replace({'target': {4: 1}}, inplace=True)
    twitter_data['text'] = twitter_data['text'].astype(str).fillna('')
    twitter_data['stemmed_content'] = twitter_data['text'].apply(stemming)
    twitter_data.to_pickle(processed_file)
    print("Processed data saved to Pickle.")

# Ensure no NaNs in stemmed_content.
twitter_data['stemmed_content'] = twitter_data['stemmed_content'].astype(
    str).fillna('')

# .values - Converts pandas Series to numpy array because many machine
# learning libraries expect numpy arrays.
x = twitter_data['stemmed_content'].values
y = twitter_data['target'].values
# print(x)
# print(y)

# Split the data into training and test sets.
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, stratify=y, random_state=2)
print(x.shape, x_train.shape, x_test.shape)

# Refer: https://drive.google.com/file/d/1G6L65uCFSg9ZaXNx0FjNBobcOcCT8whh/view?usp=sharing
vectorizer = TfidfVectorizer()

# .fit_transform()
# Learns the vocabulary (unique words) from the training data
# and then convert it into a TF-IDF numerical vectors.
x_train = vectorizer.fit_transform(x_train)

# Converts test-data into TF-IDF numerical vectors
# using the already-learned vocabulary.
x_test = vectorizer.transform(x_test)

# print(x_train)
# print(x_test)

# Create and train model using Logistic Regression algorithm.
model = LogisticRegression(max_iter=1000)
model.fit(x_train, y_train)

# Training accuracy.
x_train_prediction = model.predict(x_train)
training_data_accuracy = accuracy_score(x_train_prediction, y_train)
print('Accuracy on training data: ', training_data_accuracy)

# Test accuracy.
x_test_prediction = model.predict(x_test)
test_data_accuracy = accuracy_score(x_test_prediction, y_test)
print('Accuracy on test data: ', test_data_accuracy)

""" new_data = ['I am very happy today', 'I am sad today']
new_prediction = model.predict(new_data)
print(new_prediction) """

""" 
# Save the trained model to a file.
filename = 'finalized_model.sav'
pickle.dump(model, open(filename, 'wb')) 
"""

""" 
# Load the saved model and use it for prediction.
loaded_model = pickle.load(open('finalized_model.sav', 'rb'))

x_new = x_test[200]
print(y_test[200])

prediction = loaded_model.predict(x_new)
print(prediction)

if (prediction[0] == 0):
    print('Negative Tweet')
else:
    print('Positive Tweet') 
"""

# Visualize the results.
positive_count = np.sum(x_test_prediction == 1)
negative_count = np.sum(x_test_prediction == 0)

labels = ['Positive Tweets', 'Negative Tweets']
counts = [positive_count, negative_count]

plt.bar(labels, counts, color=['lightgreen', 'salmon'], edgecolor='black')
plt.title("Sentiment Analysis Results",
          fontsize=14, fontweight='bold')
plt.xlabel("Sentiment")
plt.ylabel("Number of Tweets")
plt.savefig('sentiment_analysis_results.png')
plt.show()
