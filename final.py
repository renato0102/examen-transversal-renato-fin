peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
    
    
}
cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],
    
}







def leer_opcion():
    while True:
        try:
            opcion = int(input("Elija la opcion que desea utilizar"))
            if 1<= opcion <= 6:
                return opcion
            else: 
                print("Debe seleccionar una opcion valida")
        except:
            print("Debe ingresar un numero entero")

def cupos_genero(genero):
    total = 0
    genero = genero.lower()

    for codigo, datos in peliculas.items():
        if datos[1].lower() == genero:
            total += cartelera[codigo][1]

    print("El total de numeros disponibles es:"), total

def busqueda_precio(precio_min, precio_max):
    resultados = []

    for codigo, datos in cartelera.items():
        precio, cupos = datos
        if precio_min <= precio <= precio_max and cupos > 0:
            titulo = peliculas[codigo][0]







while True:
    print("1) Cupos por genero")
    print("2) Busqueda de peliculas por rango de precio")
    print("3) Actualizar precio de pelicula")
    print("4) Agregar pelicula")
    print("5) Eliminar pelicula")
    print("6) Salir")
    break
opcion = leer_opcion
if opcion == 1:
    input("Ingrese el nombre del genero de la pelicula: ")
    genero = input ("Ingrese genero: ")
    cupos_genero (genero)
elif opcion == 2:
    print("Ingrese el valor minimo y maximo")
    try:
        precio_min = int(input("El precio minimo es: "))
        precio_max = int(input("El precio maximo es :"))
    except:
        print("Debe ingresar valores enteros")
        busqueda_precio (precio_min, precio_max)

        
        
elif opcion == 3:
    input ("Ingrese el codigo de la pelicula y el valor que desea asignar: ")
elif opcion == 4:
    input ("Ingrese todos los datos de la nueva pelicula: ")
elif opcion == 5:
    input("Ingrese la pelicula que quiere elimiar)")
elif opcion == 6:
    input ("Salir")
    print("Programa finalizado")