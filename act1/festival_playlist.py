
nombres = []
artistas = []
duraciones = []
popularidades = []


 

def agregar_canciones():
    try:
        n = int(input("¿Cuántas canciones deseas agregar? "))
    except ValueError:
        print("Debes ingresar un número válido.")
        return

    for i in range(n):
        print(f"\nCanción {i+1}")
        nombre = input("Nombre: ")
        artista = input("Artista: ")

        try:
            duracion = float(input("Duración en minutos: "))
            popularidad = int(input("Popularidad (1 - 100): "))
        except ValueError:
            print("Datos inválidos. Intenta nuevamente.")
            continue

        nombres.append(nombre)
        artistas.append(artista)
        duraciones.append(duracion)
        popularidades.append(popularidad)

    print("\n Canciones agregadas correctamente.")


def ver_reportes():
    if len(nombres) == 0:
        print("\n No hay canciones registradas.")
        return

    total_canciones = len(nombres)
    duracion_total = sum(duraciones)
    promedio_popularidad = sum(popularidades) / total_canciones

     
    max_pop = max(popularidades)
    indice_max = popularidades.index(max_pop)

   
    min_pop = min(popularidades)
    indice_min = popularidades.index(min_pop)

    print("\n--- REPORTES ---")
    print("Número total de canciones:", total_canciones)
    print("Duración total de la playlist:", duracion_total, "minutos")
    print(f"Canción más popular: {nombres[indice_max]} - {artistas[indice_max]} ({max_pop})")
    print(f"Canción menos popular: {nombres[indice_min]} - {artistas[indice_min]} ({min_pop})")
    print("Promedio de popularidad:", round(promedio_popularidad, 2))


def buscar_canciones():
    if len(nombres) == 0:
        print("\n No hay canciones registradas.")
        return

    print("\n1. Buscar por artista")
    print("2. Buscar por rango de popularidad")
    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        artista_buscar = input("\nIngresa el nombre del artista: ")
        encontrado = False

        for i in range(len(nombres)):
            if artistas[i].lower() == artista_buscar.lower():
                print(f"{nombres[i]} - {artistas[i]} - {duraciones[i]} min - Popularidad: {popularidades[i]}")
                encontrado = True

        if not encontrado:
            print("No se encontraron canciones de ese artista.")

    elif opcion == "2":
        try:
            minimo = int(input("Popularidad mínima: "))
            maximo = int(input("Popularidad máxima: "))
        except ValueError:
            print("Debes ingresar números válidos.")
            return

        encontrado = False

        for i in range(len(nombres)):
            if minimo <= popularidades[i] <= maximo:
                print(f"{nombres[i]} - {artistas[i]} - {duraciones[i]} min - Popularidad: {popularidades[i]}")
                encontrado = True

        if not encontrado:
            print("No se encontraron canciones en ese rango.")

    else:
        print("Opción inválida")


def playlist_recomendada():
    if len(nombres) == 0:
        print("\n No hay canciones registradas.")
        return

    promedio = sum(popularidades) / len(popularidades)

    print("\n--- PLAYLIST RECOMENDADA ---")
    print(f"(Popularidad mayor al promedio: {round(promedio,2)})")

    encontrada = False
    for i in range(len(nombres)):
        if popularidades[i] > promedio:
            print(f"{nombres[i]} - {artistas[i]} - {duraciones[i]} min - Popularidad: {popularidades[i]}")
            encontrada = True

    if not encontrada:
        print("No hay canciones recomendadas actualmente.")




def menu():
    while True:
        print("\n--- MENÚ FESTIVAL PLAYLIST ---")
        print("1. Agregar canciones")
        print("2. Ver reportes")
        print("3. Buscar canciones")
        print("4. Playlist recomendada")
        print("5. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            agregar_canciones()
        elif opcion == "2":
            ver_reportes()
        elif opcion == "3":
            buscar_canciones()
        elif opcion == "4":
            playlist_recomendada()
        elif opcion == "5":
            print("\n Gracias por usar Festival Playlist.")
            break
        else:
            print("\n Opción inválida. Intenta nuevamente.")



if __name__ == "__main__":
    menu()
