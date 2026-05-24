import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"

def buscar_libros(busqueda):
    response = requests.get(URL)

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )
    
    productos = soup.select(".product_pod")
    resultados = []

    for producto in productos:
        titulo = producto.h3.a["title"]
        precio = producto.select_one(".price_color").text
        stock = producto.select_one(".instock.availability").text.strip()

        if busqueda.lower() in titulo.lower():
            resultados.append({
                "titulo": titulo,
                "precio": precio,
                "stock": stock
        })
        
    return resultados