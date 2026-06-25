empleados = []

def mostrar_menu():
    print("MENÚ PRINCIPAL")
    print("1. Agregar empleado")
    print("2. Buscar empleado")
    print("3. Eliminar empleado")
    print("4. Actualizar estado")
    print("5. Mostrar empleados")
    print("6. Salir")

def leer_opcion():
    try:
        opcion = int(input("seleccione una opción: "))
        return opcion
    except ValueError:
        print("Debe ingresar un numero entero válido")
        return 0

def validar_nombre(nombre):
    if nombre.strip() == "":
        return False
    return True


def validar_edad(edad):
    if edad <= 0:
        return False
    return True


def validar_salario(salario):
    if salario <= 0:
        return False
    return True


def agregar_empleado(lista):
    nombre = input("Ingrese el nombre del empleado: ")
    if not validar_nombre(nombre):
        print("El nombre no es válido.")
        return

    try:
        edad = int(input("Ingrese la edad del empleado: "))
    except ValueError:
        print("La edad no es válida.")
        return

    if not validar_edad(edad):
        print("La edad no es válida.")
        return

    try:
        salario = float(input("Ingrese el salario del empleado: "))
    except ValueError:
        print("El salario no es válido.")
        return

    if not validar_salario(salario):
        print("El salario no es válido.")
        return

    empleado = {
        "nombre": nombre,
        "edad": edad,
        "salario": salario,
        "activo": False
    }

    lista.append(empleado)
    print("Empleado agregado con éxito")


def buscar_empleado(lista, nombre):
    for x in range(len(lista)):
        if lista[x]["nombre"] == nombre:
            return x
    return -1

def eliminar_empleado(lista):
    nombre = input("Ingrese el nombre del empleado a eliminar: ")
    posicion = buscar_empleado(lista, nombre)

    if posicion == -1:
        print(f"El empleado '{nombre}' no se encuentra registrado.")
    else:
        del lista[posicion]
        print("Empleado eliminado con éxito.")


def actualizar_estado(lista):
    for empleado in lista:
        if empleado["edad"] >= 18:
            empleado["activo"] = True
        else:
            empleado["activo"] = False


def mostrar_empleados(lista):
    actualizar_estado(lista)

    print("LISTA DE EMPLEADOS")

    if len(lista) == 0:
        print("No hay empleados registrados")
        return

    for empleado in lista:
        print()
        print(f"Nombre: {empleado['nombre']}")
        print(f"Edad: {empleado['edad']}")
        print(f"Salario: {empleado['salario']}")
        if empleado["activo"]:
            print("Estado: ACTIVO")
        else:
            print("Estado: INACTIVO")
        print("*" * 45)

app = True
while app:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        agregar_empleado(empleados)

    elif opcion == 2:
        nombre = input("Ingrese el nombre del empleado a buscar: ")
        posicion = buscar_empleado(empleados, nombre)

        if posicion == -1:
            print(f"El empleado '{nombre}' no se encuentra registrado.")
        else:
            print("Empleado encontrado en la posición:", posicion)
            print(f"Nombre: {empleados[posicion]['nombre']}")
            print(f"Edad: {empleados[posicion]['edad']}")
            print(f"Salario: {empleados[posicion]['salario']}")

    elif opcion == 3:
        eliminar_empleado(empleados)

    elif opcion == 4:
        actualizar_estado(empleados)
        print("Estados actualizados con éxito.")

    elif opcion == 5:
        mostrar_empleados(empleados)

    elif opcion == 6:
        print("Gracias por usar el sistema. Vuelva Pronto")
        app = False

    else:
        print("Debe ingresar una opción válida.")
