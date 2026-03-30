import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/"
headers = {"User-Agent":"Mozilla/5.0"}

response = requests.get(BASE_URL,headers=headers)
response.encoding = 'utf-8'

soup = BeautifulSoup(response.text,"html.parser")

libros = soup.find_all("article",class_="product_pod")

lineas_a_escribir = []

for libro in libros:
    titulo = libro.find("h3").find("a")["title"]
    precio = libro.find("p",class_="price_color").text
    linea_a_guardar = f"{titulo} : {precio}\n"
    lineas_a_escribir.append(linea_a_guardar)

with open("libros.txt",'w') as archivo:
    archivo.writelines(lineas_a_escribir)

print("Scrapeado completado!!!")



    