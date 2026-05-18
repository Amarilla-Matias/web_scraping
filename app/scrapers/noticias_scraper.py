import requests
from bs4 import BeautifulSoup

URL= "https://news.ycombinator.com/"

def obtener_noticias():
    response = requests.get(URL)

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )
    noticias=[]
    titulos = soup.select(".titleline a")

    for titulo in titulos:
        noticia = {
            "titulo": titulo.text,
            "link": titulo["href"]
        }
        noticias.append(noticia)
    return noticias