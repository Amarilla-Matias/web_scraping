from app.scrapers.noticias_scraper import obtener_noticias

noticias = obtener_noticias()

for noticia in noticias:
    print(noticia)