# ========================================
# Stemming
# ========================================

from nltk.stem import PorterStemmer

ps = PorterStemmer()

words = ["playing", "played", "plays", "studies"]
for word in words:
    print(ps.stem(word))
# play
# play
# play
# studi

# ========================================
# Stopwords
# ========================================

""" import nltk
from nltk.corpus import stopwords
nltk.download("stopwords")
stopword_set = set(stopwords.words('english'))
print(stopword_set) """