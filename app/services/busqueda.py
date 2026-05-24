from app.scrapers.libros_scraper import buscar_libros
from app.scrapers.libros_scraper_2 import buscar_productos_api

def buscar_en_todas_las_paginas(busqueda):

    resultados = []

    resultados.extend(
        buscar_libros(busqueda)
    )

    resultados.extend(
        buscar_productos_api
        (busqueda)
    )

    return resultados