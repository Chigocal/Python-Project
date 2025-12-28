import requests
from bs4 import BeautifulSoup

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

# Write your code below this line 👇
response = requests.get(URL)
website_html = response.content

soup = BeautifulSoup(website_html, "html.parser")
title_tag = soup.find_all(name="h3", class_="title")
title_text = []

for text in title_tag:
    title_text.append(text.getText())

title_text.reverse()

with open("./day_45/Starting Code - 100 movies to watch start/movies.txt", "w", encoding="utf-8") as file:
    for text in title_text:
        file.write(f"{text}\n")