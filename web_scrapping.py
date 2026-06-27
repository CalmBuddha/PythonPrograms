
# --------------------------
# WEB SCRAPPING
# --------------------------
# Requirements:
#   - pip install beautifulsoup4
#   - pip install requests
# --------------------------

import requests
from bs4 import BeautifulSoup

response = requests.get("https://stackoverflow.com/questions")

soup = BeautifulSoup(response.text, "html.parser")
questions = soup.select(".bb")

for question in questions:
    # title = question.select_one(".s-link").get_text(strip=True)

    # vote_tag = question.select_one(".s-post-summary--stats-item-number")
    # vote = vote_tag.get_text() if vote_tag else "0"

    title_tag = question.select_one(".s-link")
    title = title_tag.get_text() if title_tag else "No title"

    stats = question.select(".s-post-summary--stats-item-number")
    if len(stats) >= 3:
        views = stats[2].get_text(strip=True)

    print(title, " ", views)


# print("type", type(questions[0]))
# print("attributes", questions[0].attrs)
