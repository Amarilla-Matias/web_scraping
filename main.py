from app.scrapers.noticias_scraper import obtener_noticias
from app.scrapers.libros_scraper import obtener_libros
#noticias = obtener_noticias()

#for noticia in noticias:
#    print(noticia)

libros = obtener_libros()

for libro in libros:
    print(libro)
    print("-" * 50)