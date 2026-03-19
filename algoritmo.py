numeros = [2, 3, 5, 8, 21, 52, 63, 85]

def busqueda_binaria(lista, objetivo):
    inicio = 0
    fin = len(lista) - 1

    while inicio <= fin:
        medio = (inicio + fin) // 2

        if lista[medio] == objetivo:
            print(f"Número encontrado en la posición {medio}")
            return True
        elif lista[medio] < objetivo:
            inicio = medio + 1
        else:
            fin = medio - 1

    print("Número no encontrado")
    return False


def suma(lista):
    return sum(lista)

def promedio(lista):
    return sum(lista) / len(lista)

def mayor(lista):
    return max(lista)

def menor(lista):
    return min(lista)


def menu():
    opcion = ""

    while opcion != "5":
        print("\n--- MENÚ ---")
        print("1. Buscar número")
        print("2. Sumar lista")
        print("3. Promedio")
        print("4. Mayor y menor")
        print("5. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            num = int(input("Número a buscar: "))
            busqueda_binaria(numeros, num)

        elif opcion == "2":
            print(f"Suma: {suma(numeros)}")

        elif opcion == "3":
            print(f"Promedio: {promedio(numeros)}")

        elif opcion == "4":
            print(f"Mayor: {mayor(numeros)}")
            print(f"Menor: {menor(numeros)}")

        elif opcion == "5":
            print("Saliendo...")

        else:
            print("Opción inválida")


menu()
