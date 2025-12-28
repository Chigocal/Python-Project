from bs4 import BeautifulSoup 
import requests

response = requests.get("https://news.ycombinator.com/news")
website_html = response.text

soup = BeautifulSoup(website_html, "html.parser")

article_tags = soup.find_all(name="span", class_="titleline")
subtext = soup.select("td.subtext span.subline span.score")
article_texts = []
article_links = []
article_points = []

for article_tag in article_tags:
    tag = article_tag.find(name="a")
    article_text = tag.getText()
    article_link = tag.get("href")
    article_texts.append(article_text)
    article_links.append(article_link)
   
for sub in subtext:
    article_point = sub.getText()
    article_points.append(int(article_point.split(" ")[0]))


print(article_texts[article_points.index(max(article_points))])
print(article_links[article_points.index(max(article_points))])
