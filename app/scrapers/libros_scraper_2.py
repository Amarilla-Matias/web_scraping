import requests

URL = "https://fakestoreapi.com/products"

def buscar_productos_api(busqueda):

    response = requests.get(URL)

    productos = response.json()

    resultados = []

    for producto in productos:

        titulo = producto["title"]

        precio = producto["price"]

        categoria = producto["category"]

        if busqueda.lower() in titulo.lower():

            resultados.append({

                "pagina": "FakeStoreAPI",
                "titulo": titulo,
                "precio": precio,
                "categoria": categoria

            })

    return resultados