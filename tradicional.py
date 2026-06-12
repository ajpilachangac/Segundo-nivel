 

# Función para registrar los datos de la mascota
def registrar_mascota():
    print("=== Registro de Mascota ===")

    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = input("Ingrese la edad: ")

    # Se almacenan los datos en un diccionario
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }

    return mascota


# Función para mostrar la información registrada
def mostrar_mascota(mascota):
    print("\n=== Información de la Mascota ===")
    print(f"Nombre : {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad   : {mascota['edad']} años")


# Función principal
def main():
    mascota = registrar_mascota()
    mostrar_mascota(mascota)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
  