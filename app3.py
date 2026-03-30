import json
import time
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com"
headers = {"User-Agent":"Mozilla/5.0"}

url = BASE_URL

quotes_data = []

while url:
    print(f"Scrapeando: {url}")
    response = requests.get(url,headers=headers)
    soup = BeautifulSoup(response.text,"html.parser")
    
    quotes = soup.find_all("div",class_="quote")

    for quote in quotes:
        frase = quote.find("span",class_="text").text
        autor = quote.find("small",class_="author").text

        quotes_data.append({
            "frase":frase,
            "autor":autor
        })

    #Buscar el boton next si existe
    next_btn = soup.find("li",class_="next")

    if next_btn:
        next_page = next_btn.find("a")["href"]
        url = BASE_URL + next_page
    else:
        url = None
    
    time.sleep(2)

with open("quote.json","w",encoding='utf-8') as file:
    json.dump(quotes_data,file,indent=4,ensure_ascii=False)

    print("Datos guardardo en en quote.json.")

