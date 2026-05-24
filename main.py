from app.services.busqueda import buscar_en_todas_las_paginas

producto = input("Buscar libro:")

resultados = buscar_en_todas_las_paginas(producto)

if resultados:
    for resultado in resultados:
        print(resultado)
        print("-" * 50)

else:
    print("No se encontraron resultados")