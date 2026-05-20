import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"

def obtener_libros():
    response = requests.get(URL)

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )
    libros = []
    productos = soup.select(".product_pod")

    for producto in productos:
        titulo = producto.h3.a["title"]
        precio = producto.select_one(".price_color").text
        stock = producto.select_one(".instock.availability").text.strip()
        

        libro = {
            "titulo": titulo,
            "precio": precio,
            "stock": stock
        }
        libros.append(libro)
    return libros