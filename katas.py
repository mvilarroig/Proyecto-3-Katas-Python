
from functools import reduce



# 1. Escribe una función que reciba una cadena de texto como parámetro y devuelva
# un diccionario con las frecuencias de cada letra en la cadena.
# Los espacios no deben ser considerados.

def frecuencia_letras(cadena):
    frecuencias = {}
    for letra in cadena:
        if letra != " ":
            # Usamos get() para evitar KeyError: si la letra no existe pone 0
            frecuencias[letra] = frecuencias.get(letra, 0) + 1
    return frecuencias

print("--- KATA 1 ---")
print(frecuencia_letras("hola mundo"))


# 2. Dada una lista de números, obtén una nueva lista con el doble de cada valor.
# Usa la función map().

def doblar_valores(lista):
    return list(map(lambda x: x * 2, lista))

print("\n--- KATA 2 ---")
print(doblar_valores([1, 2, 3, 4, 5]))


# 3. Escribe una función que tome una lista de palabras y una palabra objetivo
# como parámetros. La función debe devolver una lista con todas las palabras
# de la lista original que contengan la palabra objetivo.

def palabras_que_contienen(lista_palabras, objetivo):
    return [palabra for palabra in lista_palabras if objetivo in palabra]

print("\n--- KATA 3 ---")
print(palabras_que_contienen(["manzana", "naranja", "mandarina", "limón"], "an"))


# 4. Genera una función que calcule la diferencia entre los valores de dos listas.
# Usa la función map().

def diferencia_listas(lista1, lista2):
    # map() aplica la resta elemento a elemento entre ambas listas
    return list(map(lambda a, b: a - b, lista1, lista2))

print("\n--- KATA 4 ---")
print(diferencia_listas([10, 20, 30], [1, 5, 10]))


# 5. Escribe una función que tome una lista de números y un valor opcional
# nota_aprobado (por defecto 5). Calcula la media y determina si es "aprobado"
# o "suspenso". Devuelve una tupla con la media y el estado.

def calcular_media_estado(numeros, nota_aprobado=5):
    media = sum(numeros) / len(numeros)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return (media, estado)

print("\n--- KATA 5 ---")
print(calcular_media_estado([4, 6, 7, 3]))
print(calcular_media_estado([2, 3, 1], nota_aprobado=5))


# 6. Escribe una función que calcule el factorial de un número de manera recursiva.

def factorial(n):
    # Caso base: el factorial de 0 y 1 es 1
    if n <= 1:
        return 1
    # Caso recursivo: n * factorial del anterior
    return n * factorial(n - 1)

print("\n--- KATA 6 ---")
print(factorial(6))


# 7. Genera una función que convierta una lista de tuplas a una lista de strings.
# Usa la función map().

def tuplas_a_strings(lista_tuplas):
    return list(map(str, lista_tuplas))

print("\n--- KATA 7 ---")
print(tuplas_a_strings([(1, 2), (3, 4), (5, 6)]))


# 8. Escribe un programa que pida al usuario dos números e intente dividirlos.
# Maneja excepciones por valor no numérico y división por cero.

def dividir_numeros():
    try:
        a = float(input("Introduce el primer número: "))
        b = float(input("Introduce el segundo número: "))
        resultado = a / b
        print(f"División exitosa: {resultado}")
    except ValueError:
        print("Error: debes introducir valores numéricos.")
    except ZeroDivisionError:
        print("Error: no se puede dividir por cero.")

print("\n--- KATA 8 ---")
# Llamada comentada para no bloquear la ejecución automática del script
# dividir_numeros()
print("(función dividir_numeros() disponible — requiere input del usuario)")


# 9. Escribe una función que tome una lista de nombres de mascotas y devuelva
# una nueva lista excluyendo mascotas prohibidas en España. Usa filter().

def filtrar_mascotas(lista_mascotas):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda m: m not in prohibidas, lista_mascotas))

print("\n--- KATA 9 ---")
print(filtrar_mascotas(["Perro", "Tigre", "Gato", "Mapache", "Conejo"]))


# 10. Escribe una función que reciba una lista de números y calcule su promedio.
# Si la lista está vacía, lanza una excepción personalizada.

class ListaVaciaError(Exception):
    pass

def promedio_lista(numeros):
    if not numeros:
        raise ListaVaciaError("La lista no puede estar vacía para calcular el promedio.")
    return sum(numeros) / len(numeros)

print("\n--- KATA 10 ---")
try:
    print(promedio_lista([10, 20, 30]))
    print(promedio_lista([]))
except ListaVaciaError as e:
    print(f"Excepción capturada: {e}")


# 11. Escribe un programa que pida al usuario su edad. Maneja excepciones por
# valor no numérico o fuera del rango 0-120.

def pedir_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            raise ValueError("La edad debe estar entre 0 y 120.")
        print(f"Edad válida: {edad}")
    except ValueError as e:
        print(f"Error: {e}")

print("\n--- KATA 11 ---")
# pedir_edad()
print("(función pedir_edad() disponible — requiere input del usuario)")


# 12. Genera una función que, al recibir una frase, devuelva una lista con la
# longitud de cada palabra. Usa la función map().

def longitud_palabras(frase):
    return list(map(len, frase.split()))

print("\n--- KATA 12 ---")
print(longitud_palabras("Hola mundo como estás"))


# 13. Genera una función que, para un conjunto de caracteres, devuelva una lista
# de tuplas con cada letra en mayúsculas y minúsculas (sin repetidas).
# Usa la función map().

def mayusculas_minusculas(caracteres):
    # set() elimina duplicados antes de aplicar map()
    unicos = set(caracteres)
    return list(map(lambda c: (c.upper(), c.lower()), unicos))

print("\n--- KATA 13 ---")
print(mayusculas_minusculas("aAbBcC"))


# 14. Crea una función que retorne las palabras de una lista que comiencen con
# una letra en específico. Usa la función filter().

def palabras_por_letra(lista, letra):
    return list(filter(lambda p: p.startswith(letra), lista))

print("\n--- KATA 14 ---")
print(palabras_por_letra(["manzana", "pera", "melón", "plátano", "mango"], "m"))


# 15. Crea una función lambda que sume 3 a cada número de una lista dada.

sumar_tres = lambda lista: list(map(lambda x: x + 3, lista))

print("\n--- KATA 15 ---")
print(sumar_tres([1, 2, 3, 4, 5]))


# 16. Escribe una función que tome una cadena de texto y un entero n como
# parámetros y devuelva una lista de todas las palabras más largas que n.
# Usa la función filter().

def palabras_mas_largas(cadena, n):
    return list(filter(lambda p: len(p) > n, cadena.split()))

print("\n--- KATA 16 ---")
print(palabras_mas_largas("el gato come pescado en el jardín", 3))


# 17. Crea una función que tome una lista de dígitos y devuelva el número
# correspondiente. Por ejemplo, [5,7,2] → 572. Usa la función reduce().

def digitos_a_numero(digitos):
    # reduce() va acumulando: toma el acumulado, lo multiplica por 10 y suma el siguiente dígito
    return reduce(lambda acum, d: acum * 10 + d, digitos)

print("\n--- KATA 17 ---")
print(digitos_a_numero([5, 7, 2]))


# 18. Escribe un programa que cree una lista de diccionarios con información de
# estudiantes (nombre, edad, calificación) y use filter para extraer los
# estudiantes con calificación >= 90.

estudiantes = [
    {"nombre": "Ana", "edad": 20, "calificacion": 95},
    {"nombre": "Luis", "edad": 22, "calificacion": 78},
    {"nombre": "María", "edad": 21, "calificacion": 91},
    {"nombre": "Carlos", "edad": 23, "calificacion": 85},
    {"nombre": "Sofía", "edad": 20, "calificacion": 90},
]

aprobados_alto = list(filter(lambda e: e["calificacion"] >= 90, estudiantes))

print("\n--- KATA 18 ---")
for e in aprobados_alto:
    print(e)


# 19. Crea una función lambda que filtre los números impares de una lista dada.

filtrar_impares = lambda lista: list(filter(lambda x: x % 2 != 0, lista))

print("\n--- KATA 19 ---")
print(filtrar_impares([1, 2, 3, 4, 5, 6, 7, 8, 9]))


# 20. Para una lista con elementos de tipo integer y string, obtén una nueva lista
# solo con los valores int. Usa la función filter().

def solo_enteros(lista):
    return list(filter(lambda x: isinstance(x, int), lista))

print("\n--- KATA 20 ---")
print(solo_enteros([1, "hola", 2, "mundo", 3, True]))


# 21. Crea una función que calcule el cubo de un número dado mediante una
# función lambda.

cubo = lambda x: x ** 3

print("\n--- KATA 21 ---")
print(cubo(4))


# 22. Dada una lista numérica, obtén el producto total de los valores.
# Usa la función reduce().

def producto_total(lista):
    return reduce(lambda a, b: a * b, lista)

print("\n--- KATA 22 ---")
print(producto_total([1, 2, 3, 4, 5]))


# 23. Concatena una lista de palabras. Usa la función reduce().

def concatenar_palabras(palabras):
    return reduce(lambda a, b: a + " " + b, palabras)

print("\n--- KATA 23 ---")
print(concatenar_palabras(["Hola", "mundo", "desde", "Python"]))


# 24. Calcula la diferencia total en los valores de una lista. Usa la función reduce().

def diferencia_total(lista):
    # reduce() va restando cada elemento al acumulado anterior
    return reduce(lambda a, b: a - b, lista)

print("\n--- KATA 24 ---")
print(diferencia_total([100, 20, 10, 5]))


# 25. Crea una función que cuente el número de caracteres en una cadena de texto.

def contar_caracteres(cadena):
    return len(cadena)

print("\n--- KATA 25 ---")
print(contar_caracteres("Hola, mundo!"))


# 26. Crea una función lambda que calcule el resto de la división entre dos
# números dados.

resto_division = lambda a, b: a % b

print("\n--- KATA 26 ---")
print(resto_division(17, 5))


# 27. Crea una función que calcule el promedio de una lista de números.

def calcular_promedio(lista):
    return sum(lista) / len(lista)

print("\n--- KATA 27 ---")
print(calcular_promedio([10, 20, 30, 40, 50]))


# 28. Crea una función que busque y devuelva el primer elemento duplicado en
# una lista dada.

def primer_duplicado(lista):
    vistos = set()
    for elemento in lista:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None  # No hay duplicados

print("\n--- KATA 28 ---")
print(primer_duplicado([1, 3, 5, 3, 7, 1]))


# 29. Crea una función que convierta una variable en string y enmascare todos
# los caracteres con '#' excepto los últimos cuatro.

def enmascarar(valor):
    texto = str(valor)
    # Si tiene 4 o menos caracteres no hay nada que enmascarar
    if len(texto) <= 4:
        return texto
    return "#" * (len(texto) - 4) + texto[-4:]

print("\n--- KATA 29 ---")
print(enmascarar(1234567890))
print(enmascarar("micontraseña"))


# 30. Crea una función que determine si dos palabras son anagramas.

def son_anagramas(palabra1, palabra2):
    # sorted() ordena las letras de cada palabra para compararlas
    return sorted(palabra1.lower()) == sorted(palabra2.lower())

print("\n--- KATA 30 ---")
print(son_anagramas("amor", "roma"))
print(son_anagramas("hola", "adios"))


# 31. Crea una función que solicite al usuario una lista de nombres y luego un
# nombre para buscar. Si está en la lista, imprime un mensaje; si no, lanza
# una excepción.

class NombreNoEncontradoError(Exception):
    pass

def buscar_nombre_en_lista():
    entrada = input("Introduce nombres separados por coma: ")
    nombres = [n.strip() for n in entrada.split(",")]
    buscar = input("¿Qué nombre quieres buscar? ")
    if buscar in nombres:
        print(f"'{buscar}' fue encontrado en la lista.")
    else:
        raise NombreNoEncontradoError(f"'{buscar}' no está en la lista.")

print("\n--- KATA 31 ---")
# buscar_nombre_en_lista()
print("(función buscar_nombre_en_lista() disponible — requiere input del usuario)")


# 32. Crea una función que tome un nombre completo y una lista de empleados,
# busque el nombre y devuelva el puesto; si no está, devuelve un mensaje.

def buscar_empleado(nombre_completo, empleados):
    for empleado in empleados:
        if empleado["nombre"] == nombre_completo:
            return empleado["puesto"]
    return "Esta persona no trabaja aquí."

print("\n--- KATA 32 ---")
empleados = [
    {"nombre": "Ana García", "puesto": "Desarrolladora"},
    {"nombre": "Luis Martínez", "puesto": "Diseñador"},
    {"nombre": "María López", "puesto": "Product Manager"},
]
print(buscar_empleado("Luis Martínez", empleados))
print(buscar_empleado("Juan Pérez", empleados))


# 33. Crea una función lambda que sume elementos correspondientes de dos listas.

sumar_listas = lambda l1, l2: list(map(lambda a, b: a + b, l1, l2))

print("\n--- KATA 33 ---")
print(sumar_listas([1, 2, 3], [4, 5, 6]))


# 34. Crea la clase Arbol con los métodos: crecer_tronco, nueva_rama,
# crecer_ramas, quitar_rama e info_arbol.

class Arbol:
    def __init__(self):
        self.tronco = 1       # Longitud inicial del tronco
        self.ramas = []       # Lista vacía de ramas

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        # Cada nueva rama empieza con longitud 1
        self.ramas.append(1)

    def crecer_ramas(self):
        # Incrementamos cada rama en 1 usando una lista por comprensión
        self.ramas = [rama + 1 for rama in self.ramas]

    def quitar_rama(self, posicion):
        # pop() elimina el elemento en el índice dado y reordena la lista
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)
        else:
            print(f"Posición {posicion} fuera de rango.")

    def info_arbol(self):
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": self.ramas,
        }


print("\n--- KATA 34 ---")

# a. Crear un árbol
a = Arbol()

# b. Hacer crecer el tronco una unidad
a.crecer_tronco()

# c. Añadir una nueva rama
a.nueva_rama()

# d. Hacer crecer todas las ramas una unidad
a.crecer_ramas()

# e. Añadir dos nuevas ramas
a.nueva_rama()
a.nueva_rama()

# f. Retirar la rama situada en la posición 2
a.quitar_rama(2)

# g. Obtener información sobre el árbol
print(a.info_arbol())


# 35. Crea la clase UsuarioBanco que representa a un usuario de un banco con su
# nombre, saldo y si tiene o no cuenta corriente.
# Métodos: retirar_dinero, transferir_dinero, agregar_dinero.

class SaldoInsuficienteError(Exception):
    pass

class SinCuentaCorrienteError(Exception):
    pass

class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente  # True o False

    def agregar_dinero(self, cantidad):
        self.saldo += cantidad
        print(f"{self.nombre} recibe {cantidad}. Saldo actual: {self.saldo}")

    def retirar_dinero(self, cantidad):
        if not self.cuenta_corriente:
            raise SinCuentaCorrienteError(f"{self.nombre} no tiene cuenta corriente.")
        if cantidad > self.saldo:
            raise SaldoInsuficienteError(
                f"{self.nombre} no tiene saldo suficiente. Saldo: {self.saldo}, intento retirar: {cantidad}."
            )
        self.saldo -= cantidad
        print(f"{self.nombre} retira {cantidad}. Saldo actual: {self.saldo}")

    def transferir_dinero(self, cantidad, destinatario):
        # Primero restamos del origen (puede lanzar excepción)
        self.retirar_dinero(cantidad)
        # Si no hubo error, añadimos al destino
        destinatario.agregar_dinero(cantidad)
        print(f"Transferencia de {cantidad} de {self.nombre} a {destinatario.nombre} completada.")


print("\n--- KATA 35 ---")

# a. Crear dos usuarios
alicia = UsuarioBanco("Alicia", 100, True)
bob = UsuarioBanco("Bob", 50, True)

# b. Agregar 20 unidades al saldo de Bob
bob.agregar_dinero(20)

# c. Transferir 80 unidades de Bob a Alicia
try:
    bob.transferir_dinero(80, alicia)
except (SaldoInsuficienteError, SinCuentaCorrienteError) as e:
    print(f"Error en transferencia: {e}")

# d. Retirar 50 unidades del saldo de Alicia
try:
    alicia.retirar_dinero(50)
except (SaldoInsuficienteError, SinCuentaCorrienteError) as e:
    print(f"Error al retirar: {e}")


# 36. Crea una función llamada procesar_texto que procesa un texto según la opción
# especificada: "contar", "reemplazar" o "eliminar".

def contar_palabras(texto):
    frecuencias = {}
    for palabra in texto.split():
        # Normalizamos a minúsculas para contar sin distinguir mayúsculas
        palabra = palabra.lower()
        frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
    return frecuencias

def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    return texto.replace(palabra_original, palabra_nueva)

def eliminar_palabra(texto, palabra):
    # Dividimos, filtramos y volvemos a unir para eliminar todas las apariciones
    return " ".join(w for w in texto.split() if w.lower() != palabra.lower())

def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        # args esperados: (palabra_original, palabra_nueva)
        return reemplazar_palabras(texto, *args)
    elif opcion == "eliminar":
        # args esperados: (palabra,)
        return eliminar_palabra(texto, *args)
    else:
        raise ValueError(f"Opción no reconocida: '{opcion}'. Usa 'contar', 'reemplazar' o 'eliminar'.")


print("\n--- KATA 36 ---")
texto_ejemplo = "el gato come pescado y el perro también come"

print(procesar_texto(texto_ejemplo, "contar"))
print(procesar_texto(texto_ejemplo, "reemplazar", "gato", "pájaro"))
print(procesar_texto(texto_ejemplo, "eliminar", "el"))


# 37. Genera un programa que indique si es de noche, de día o de tarde según la
# hora proporcionada por el usuario.

def momento_del_dia(hora):
    if 6 <= hora < 12:
        return "Es de día (mañana)."
    elif 12 <= hora < 21:
        return "Es de tarde."
    else:
        return "Es de noche."

print("\n--- KATA 37 ---")
# Simulamos distintas horas sin requerir input del usuario
for hora_prueba in [3, 9, 15, 22]:
    print(f"Hora {hora_prueba}:00 -> {momento_del_dia(hora_prueba)}")


# 38. Escribe un programa que determine qué calificación en texto tiene un alumno
# según su calificación numérica.
# 0-69: insuficiente | 70-79: bien | 80-89: muy bien | 90-100: excelente

def calificacion_texto(nota):
    if 0 <= nota <= 69:
        return "insuficiente"
    elif 70 <= nota <= 79:
        return "bien"
    elif 80 <= nota <= 89:
        return "muy bien"
    elif 90 <= nota <= 100:
        return "excelente"
    else:
        return "nota fuera de rango (debe estar entre 0 y 100)"

print("\n--- KATA 38 ---")
for nota_prueba in [45, 73, 85, 97, 110]:
    print(f"Nota {nota_prueba} -> {calificacion_texto(nota_prueba)}")


# 39. Escribe una función que tome figura ("rectangulo", "circulo" o "triangulo")
# y datos (tupla con los valores necesarios) y calcule el área.

import math

def calcular_area(figura, datos):
    if figura == "rectangulo":
        # datos = (base, altura)
        base, altura = datos
        return base * altura
    elif figura == "circulo":
        # datos = (radio,)
        radio = datos[0]
        return math.pi * radio ** 2
    elif figura == "triangulo":
        # datos = (base, altura)
        base, altura = datos
        return (base * altura) / 2
    else:
        raise ValueError(f"Figura '{figura}' no reconocida.")

print("\n--- KATA 39 ---")
print(f"Rectángulo (5x3): {calcular_area('rectangulo', (5, 3))}")
print(f"Círculo (r=4): {calcular_area('circulo', (4,)):.4f}")
print(f"Triángulo (b=6, h=8): {calcular_area('triangulo', (6, 8))}")


# 40. Escribe un programa que calcule el monto final de una compra aplicando un
# cupón de descuento si el usuario lo indica.

def calcular_compra():
    try:
        precio = float(input("Introduce el precio original del artículo: "))
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")

        tiene_cupon = input("¿Tienes un cupón de descuento? (sí/no): ").strip().lower()

        if tiene_cupon == "sí" or tiene_cupon == "si":
            descuento = float(input("Introduce el valor del cupón de descuento: "))
            if descuento > 0:
                precio_final = precio - descuento
                # Evitamos precios negativos si el cupón supera el precio
                precio_final = max(precio_final, 0)
                print(f"Descuento aplicado. Precio final: {precio_final:.2f}")
            else:
                print("El cupón no es válido (debe ser mayor a 0). Precio final sin descuento.")
                print(f"Precio final: {precio:.2f}")
        elif tiene_cupon == "no":
            print(f"Sin descuento. Precio final: {precio:.2f}")
        else:
            print("Respuesta no reconocida. Precio final sin descuento.")
            print(f"Precio final: {precio:.2f}")

    except ValueError as e:
        print(f"Error: {e}")

print("\n--- KATA 40 ---")
# calcular_compra()
print("(función calcular_compra() disponible — requiere input del usuario)")
