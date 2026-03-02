import requests
from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

ZILLOW_URL = "https://appbrewery.github.io/Zillow-Clone/"
FORM_URL = "https://forms.gle/DPQA84zbHNZ13g25A"

# BEAUTIFUL SOUP SECTION
response = requests.get(ZILLOW_URL)
website_html = response.content
soup = BeautifulSoup(website_html, "html.parser")

price_tag = soup.select("#zpid_2056905294 > div > div.StyledPropertyCardDataWrapper > div.StyledPropertyCardDataArea-fDSTNn > div > span")
address_tag = soup.select("#zpid_2056905294 > div > div.StyledPropertyCardDataWrapper > a > address")
link_tag = soup.select("#zpid_2056905294 > div > div.StyledPropertyCardDataWrapper > a")

prices = []
addresses = []
links = []

for tag in price_tag:
    price = tag.get_text().replace("+", "/").split("/")[0]
    prices.append(price)

for tag in address_tag:
    address = tag.get_text().strip().replace("|", "")
    addresses.append(address)

for tag in link_tag:
    link = tag.get("href")
    links.append(link)  

# SELENIUM SECTION

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

try:
   
    for n in range(len(addresses)):

        driver.get(FORM_URL)
        time.sleep(1)

        address_input = driver.find_element(By.CSS_SELECTOR, "#mG61Hd > div.RH5hzf.RLS9Fe > div > div.o3Dpx > div:nth-child(1) > div > div > div.AgroKb > div > div.aCsJod.oJeWuf > div > div.Xb9hP > input")
        price_input = driver.find_element(By.CSS_SELECTOR, "#mG61Hd > div.RH5hzf.RLS9Fe > div > div.o3Dpx > div:nth-child(2) > div > div > div.AgroKb > div > div.aCsJod.oJeWuf > div > div.Xb9hP > input")
        link_input = driver.find_element(By.CSS_SELECTOR, "#mG61Hd > div.RH5hzf.RLS9Fe > div > div.o3Dpx > div:nth-child(3) > div > div > div.AgroKb > div > div.aCsJod.oJeWuf > div > div.Xb9hP > input")
        submit_btn = driver.find_element(By.CSS_SELECTOR, "#mG61Hd > div.RH5hzf.RLS9Fe > div > div.ThHDze > div.DE3NNc.CekdCb > div.lRwqcd > div > span")

        address_input.send_keys(addresses[n])
        price_input.send_keys(prices[n])
        link_input.send_keys(links[n])
        submit_btn.click()
        print(f"Finished item {n+1}/{len(addresses)}")
except Exception as e:
    print(f"Error: {e}")

finally:
    driver.quit()
