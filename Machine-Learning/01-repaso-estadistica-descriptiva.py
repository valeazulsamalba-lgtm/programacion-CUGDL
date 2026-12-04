
# nombre= input("Cual es tu nombre?")
# carrera= input("Que carrera estudias?")
# edad= input("Que edad tienes?")
# print(f"Hola {nombre}, estudias {carrera}, tienes {edad} años")

# peso= float(input("Cual es tu peso?"))
# altura= float(input("Cual es tu altura?"))
# imc= peso / (altura ** 2)
# print(f"Tu indice de masa corporal es {imc:.2f}")

# na= float(input("Añade un numero entero:"))
# nb= float(input("Añade un segundo numero entero:"))
# suma= na + nb
# resta= na - nb
# mul= na * nb
# div= na / nb
# print(f" El resultado de la suma es: {suma}, el resultado de la resta es: {resta}, el resultado de la multiplicacion es: {mul}, el resultado de la division es: {div}")

# nombre= input("Cual es tu nombre?")
# veces= int(input("Cuantas veces se repetira?"))
# for i in range(veces):
#    print(nombre)

# edad= int(input("Cual es tu edad?"))
# if edad > 18:
#    print("Eres mayor de edad")
# else:
#    print("Eres menor de edad")

# contra_ini= "AbcDPassword"
# contra_usu= input("Introduce la contraseña: ")
# if contra_ini.lower() == contra_usu.lower():
#    print("La contraseña coincide")
# else:
#    print("La contraseña no coincide")

# numero= int(input("Escribe un numero: "))
# if numero % 2 == 0:
#    print("El numero es par")
# else:
#    print("El numero no es par")   

# palabra= input("Escribe una palabra: ")
# for i in range(10):
#    print(palabra)

# for i in range (1,11):
#    print(f"8 x {i} = {8 * i}")

# materias=["Matematicas", "Fisica", "Programacion", "Ingles", "Ciencias"]
# print(materias)

# materias=["Matematicas", "Fisica", "Programacion", "Ingles", "Ciencias"]
# cali=[]
# for materia in materias:
#    nota=input(f"Cual es tu calificacion en {materia}: ")
#    cali.append(nota)
# for materia, nota in zip(materias, cali):
#    print(f"En {materia} has obtenido {nota}")

# def saludar():
#     print("¡Buen día!")
# saludar()

# def calcular_media(numeros):
#     if not numeros:
#         return 0
#     return sum(numeros) / len(numeros)
# print(calcular_media([10, 8, 9, 7]))

# def calcular_moda(numeros):
#     if not numeros:
#         return None
    
#     conteo = {}
#     for num in numeros:
#         conteo[num] = conteo.get(num, 0) + 1
    
#     max_frecuencia = max(conteo.values())
#     modas = [num for num, frec in conteo.items() if frec == max_frecuencia]
    
#     return modas[0] if len(modas) == 1 else modas
# print(calcular_moda([1, 2, 2, 3, 4]))

def calcular_mediana(numeros):
    if not numeros:
        return None
    ordenados = sorted(numeros)
    n = len(ordenados)
    mitad = n // 2
    if n % 2 != 0:
        return ordenados[mitad]
    else:
        return (ordenados[mitad - 1] + ordenados[mitad]) / 2
print(calcular_mediana([1, 3, 5]))