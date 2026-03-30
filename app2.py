import csv
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/"
headers = {"User-Agent":"Mozilla/5.0"}

response = requests.get(BASE_URL,headers=headers)
response.encoding = 'utf-8'

soup = BeautifulSoup(response.text,"html.parser")

libros = soup.find_all("article",class_="product_pod")

with open("libros.csv","w",newline="",encoding='utf-8') as archivo:
    writer = csv.writer(archivo)
    writer.writerow(["Titulo","Precio"])

    for libro in libros:
        titulo = libro.find("h3").find("a")["title"]
        precio = libro.find("p",class_="price_color").text

        writer.writerow([titulo,precio])
    
print("Scrapeado completado y guardado en archivo csv")

