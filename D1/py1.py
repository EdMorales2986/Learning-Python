import D1.py1const as PyConst

# print('hello world');
user1, user2 = "John", "Jane"
PI = PyConst.PI
ABC = PyConst.ABC
Boing737 = PyConst.Airplane("Boeing 737", 200)


def greet(name):
    print(
        f"Hello, {name}!"
    )  # formatted string literal, allows embedding expressions inside string literals
    print(f"PI is approximately {PI}")
    print(f"The first three letters of the alphabet are: {ABC[:3]}")


def ask_name():
    name = input("What is your name? ")
    greet(name)


def ask_age():
    age = input("What is your age? ")
    try:
        age = int(age)
    except ValueError:
        print("That's not a valid number!")
        return
    if age < 0:
        print("Age cannot be negative!")
        return
    elif age > 120:
        print("That's an unrealistic age!")
        return
    print(f"You are {age} years old!")


def calif():
    calif = float(input("Introduce tu calificación: "))
    if calif >= 90:
        print("¡Felicidades! Has aprobado con una calificación sobresaliente.")
    elif calif >= 70 and calif < 90:
        print("Has aprobado satisfactoriamente.")
    elif calif >= 60 and calif < 70:
        print("Has aprobado, pero necesitas mejorar un poco.")
    elif calif >= 0 and calif < 60:
        print(
            "Lo siento, has suspendido. Debes esforzarte más en la próxima evaluación."
        )
    else:
        print("Calificación no válida. Por favor, introduce un número entre 0 y 100.")


def chose_rgb():
    print("Elige un color RGB:")
    r = int(input("Rojo (0-255): "))
    g = int(input("Verde (0-255): "))
    b = int(input("Azul (0-255): "))

    if 0 <= r <= 255 and 0 <= g <= 255 and 0 <= b <= 255:
        print(f"Color seleccionado: RGB({r}, {g}, {b})")
    else:
        print("Valores fuera de rango. Deben estar entre 0 y 255.")


def choose_vehicle():
    print("Elige un vehículo:")
    print("1. Coche")
    print("2. Moto")
    print("3. Bicicleta")

    choice = input("Introduce el número de tu elección: ")

    match choice:
        case "1":
            print("Has elegido un coche.")
            print("¿Qué tipo de coche prefieres?")
            print("1. Eléctrico")
            print("2. Híbrido")
            print("3. Gasolina")
            match input("Introduce el número de tu elección: "):
                case "1":
                    print("Has elegido un coche eléctrico.")
                case "2":
                    print("Has elegido un coche híbrido.")
                case "3":
                    print("Has elegido un coche de gasolina.")
                case _:
                    print("Opción no válida.")
        case "2":
            print("Has elegido una moto.")
            print("¿Qué tipo de moto prefieres?")
            print("1. Deportiva")
            print("2. Cruiser")
            print("3. Touring")
            match input("Introduce el número de tu elección: "):
                case "1":
                    print("Has elegido una moto deportiva.")
                case "2":
                    print("Has elegido una moto cruiser.")
                case "3":
                    print("Has elegido una moto touring.")
                case _:
                    print("Opción no válida.")
        case "3":
            print("Has elegido una bicicleta.")
            print("¿Qué tipo de bicicleta prefieres?")
            print("1. Montaña")
            print("2. Ruta")
            print("3. Híbrida")
            match input("Introduce el número de tu elección: "):
                case "1":
                    print("Has elegido una bicicleta de montaña.")
                case "2":
                    print("Has elegido una bicicleta de ruta.")
                case "3":
                    print("Has elegido una bicicleta híbrida.")
                case _:
                    print("Opción no válida.")
        case _:
            print("Opción no válida.")


def number_forward_and_backward():
    for i in range(1, 11):
        print(i)
    for i in range(10, 0, -1):
        print(i)


def fruit_counter():
    fruits = ["apple", "banana", "orange", "apple", "banana", "apple"]
    fruit_count = {}

    for fruit in fruits:
        if fruit in fruit_count:
            fruit_count[fruit] += 1
        else:
            fruit_count[fruit] = 1

    for fruit, count in fruit_count.items():
        print(f"{fruit}: {count}")


def timer():
    time = int(input("Introduce el tiempo en segundos: "))
    while time > 0:
        print(f"Tiempo restante: {time} segundos")
        time -= 1

    print("¡Tiempo agotado!")


def sum_numbers():
    a = int(input("Introduce el primer número: "))
    b = int(input("Introduce el segundo número: "))
    result = PyConst.sum_numbers(a, b)
    print(f"La suma de {a} y {b} es: {result}")


# greet(user1)
# greet(user2)
# ask_name()
# ask_age()
# calif()
# chose_rgb()
# choose_vehicle()
# number_forward_and_backward()
# fruit_counter()
# timer()
# sum_numbers()

# Boing737.display_info()
# print(f"Modelo: {Boing737.model}, Capacidad: {Boing737.capacity} pasajeros")

# ---------------------------------------------------------------------------------------------------------------------------------------------------------- #
# print("¡Gracias por \"usar\" el programa! \n\t\t Goodbye for now, this isn\'t the end.")

# x = 10
# y = 20
# print("El valor de x es {} y el valor de y es {}.".format(x, y))
# print(f"El valor de x es {x} y el valor de y es {y}.")


def operations():
    print("Operaciones disponibles:")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Módulo")
    print("6. Potencia")
    print("7. Raíz cuadrada")
    print("8. Salir")

    choice = input("Selecciona una operación (1-8): ")
    match choice:
        case "1":
            a = float(input("Introduce el primer número: "))
            b = float(input("Introduce el segundo número: "))
            print(f"La suma de {a} y {b} es: {a + b}")
        case "2":
            a = float(input("Introduce el primer número: "))
            b = float(input("Introduce el segundo número: "))
            print(f"La resta de {a} y {b} es: {a - b}")
        case "3":
            a = float(input("Introduce el primer número: "))
            b = float(input("Introduce el segundo número: "))
            print(f"La multiplicación de {a} y {b} es: {a * b}")
        case "4":
            a = float(input("Introduce el primer número: "))
            b = float(input("Introduce el segundo número: "))
            if b != 0:
                print(f"La división de {a} y {b} es: {a / b}")
            else:
                print("Error: División por cero no permitida.")
        case "5":
            a = float(input("Introduce el primer número: "))
            b = float(input("Introduce el segundo número: "))
            if b != 0:
                print(f"El módulo de {a} y {b} es: {a % b}")
            else:
                print("Error: División por cero no permitida.")
        case "6":
            a = float(input("Introduce la base: "))
            b = float(input("Introduce el exponente: "))
            print(f"{a} elevado a {b} es: {a**b}")
        case "7":
            a = float(input("Introduce el número para calcular la raíz cuadrada: "))
            if a >= 0:
                print(f"La raíz cuadrada de {a} es: {a**0.5}")
            else:
                print(
                    "Error: No se puede calcular la raíz cuadrada de un número negativo."
                )
        case "8":
            print("Saliendo del programa. ¡Hasta luego!")
            return
        case _:
            print("Opción no válida. Por favor, selecciona una operación válida.")


# operations()

# print(f"π = {round(3.14159, 2)}")
