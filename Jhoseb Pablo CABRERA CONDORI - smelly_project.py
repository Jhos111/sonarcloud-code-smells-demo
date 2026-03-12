# Mini proyecto con múltiples Code Smells para análisis con SonarQube

import math
import random
import os
import sys

# ============================================
# ERRORES CRÍTICOS Y VULNERABILIDADES
# ============================================

# 1: Contraseña hardcodeada (Security Hotspot)
PASSWORD = "admin12345"

# 2: SQL Injection vulnerability
def buscar_usuario(nombre):
    query = "SELECT * FROM usuarios WHERE nombre = '" + nombre + "'"
    return query

# 3: Uso de eval() - peligroso
def ejecutar_codigo(codigo):
    return eval(codigo)

# 4: Path traversal vulnerability
def leer_archivo(nombre):
    with open("/var/data/" + nombre, "r") as f:
        return f.read()

# 5: Weak cryptography
def hash_password(pwd):
    import hashlib
    return hashlib.md5(pwd.encode()).hexdigest()

# ============================================
# CODE SMELLS EXISTENTES MEJORADOS
# ============================================

# 6: nombre de variable poco claro (más ejemplos)
a = 0
b = 1
c = 2
xx = "test"
yy = 100

# 7: función demasiado larga y compleja (versión extendida)
def procesar(lista):
    total = 0
    for i in lista:
        total = total + i
    for i in lista:
        total = total + i  # duplicación de código
    for i in lista:
        total = total + i
    for i in lista:  # más duplicación
        total = total + i
    print("Resultado:", total)
    if total > 100:
        print("Grande")
    elif total > 50:
        print("Mediano")
    elif total > 25:
        print("Chico")
    else:
        print("Pequeño")
    for i in range(10):
        print(i)
    for j in range(5):  # bucle adicional innecesario
        print(j)
    return total

# 8: función con demasiados parámetros (versión extrema)
def calcular(a, b, c, d, e, f, g, h, i, j, k, l):
    return a + b + c + d + e + f + g + h + i + j + k + l

# 9: código duplicado masivo
def area_circulo(r):
    return math.pi * r * r

def area_circulo2(r):
    return math.pi * r * r

def area_circulo3(r):
    return math.pi * r * r

def perimetro_circulo(r):
    return 2 * math.pi * r

def perimetro_circulo2(r):
    return 2 * math.pi * r

# 10: Clase con demasiadas responsabilidades (God Class)
class Sistema:
    def __init__(self):
        self.data = []
        self.config = {}
        self.users = []
        self.logs = []
    
    def procesar_datos(self):
        pass
    
    def guardar_db(self):
        pass
    
    def enviar_email(self):
        pass
    
    def generar_reporte(self):
        pass
    
    def backup(self):
        pass
    
    def autenticar(self):
        pass

# 11: variable global innecesaria (más ejemplos)
contador_global = 0
total_global = 0
nombre_global = "test"
lista_global = []

# 12: función que modifica variable global
def incrementar():
    global contador_global
    contador_global = contador_global + 1

def decrementar():
    global contador_global
    contador_global = contador_global - 1

def reiniciar():
    global contador_global
    contador_global = 0

# 13: uso innecesario de else (más ejemplos)
def es_par(n):
    if n % 2 == 0:
        return True
    else:
        return False

def es_positivo(n):
    if n > 0:
        return True
    else:
        return False

def es_valido(x):
    if x is not None:
        return True
    else:
        return False

# 14: complejidad ciclomática alta (nested ifs profundos)
def decision(x):
    if x > 0:
        if x > 10:
            if x > 20:
                if x > 30:
                    if x > 40:
                        print("extremadamente grande")

# 15: Más números mágicos
def descuento(precio):
    return precio * 0.873

def calcular_impuesto(monto):
    return monto * 0.18

def convertir_dolares(pesos):
    return pesos * 0.058

def calcular_interes(capital):
    return capital * 0.15 * 12

# 16: funciones que no se usan (más ejemplos)
def funcion_inutil():
    print("Nunca se usa")

def funcion_inutil2():
    return 42

def funcion_inutil3():
    pass

def funcion_inutil4(x, y):
    return x + y

# 17: print para debugging (más ejemplos)
def debug(valor):
    print("DEBUG:", valor)

def debug2(msg):
    print("DEBUG INFO:", msg)

def debug3(obj):
    print("DEBUG OBJ:", str(obj))

# 18: listas creadas manualmente innecesariamente
lista = []
lista.append(1)
lista.append(2)
lista.append(3)

lista2 = []
lista2.append("a")
lista2.append("b")
lista2.append("c")

lista3 = []
lista3.append(10)
lista3.append(20)
lista3.append(30)

# 19: comparaciones redundantes
def es_cero(x):
    if x == 0:
        return True
    else:
        return False

def es_vacio(s):
    if len(s) == 0:
        return True
    else:
        return False

def es_none(val):
    if val == None:
        return True
    else:
        return False

# 20: variables redefinidas
def ejemplo():
    x = 5
    x = 7
    x = 10
    return x

def ejemplo2():
    nombre = "Juan"
    nombre = "Pedro"
    nombre = "Maria"
    return nombre

# 21: Excepciones vacías (mal manejo)
def dividir(a, b):
    try:
        return a / b
    except:
        pass

def leer_archivo_mal(nombre):
    try:
        with open(nombre, 'r') as f:
            return f.read()
    except Exception as e:
        pass

# 22: Recursos no cerrados correctamente
def leer_sin_cerrar(nombre):
    f = open(nombre, 'r')
    return f.read()
    # f nunca se cierra

# 23: Importaciones no usadas
import json
import datetime
import re
import urllib.request

# 24: Código muerto (dead code)
def funcion_con_codigo_muerto(x):
    if True:
        return x
    else:
        return x * 2  # nunca se ejecuta

# 25: Métodos duplicados en clases
class Calculadora:
    def sumar(self, a, b):
        return a + b
    
    def sumar2(self, a, b):
        return a + b
    
    def restar(self, a, b):
        return a - b
    
    def restar2(self, a, b):
        return a - b

# 26: String concatenation en loop (ineficiente)
def concatenar(items):
    resultado = ""
    for item in items:
        resultado = resultado + item
    return resultado

# 27: Uso de wildcard imports
from math import *

# 28: Funciones con nombres confusos
def x(y, z):
    return y + z

def abc(defg):
    return defg * 2

# 29: Booleanos literales en condicionales
def check(flag):
    if flag == True:
        return "si"
    else:
        return "no"

# 30: Función que hace demasiadas cosas (versión extendida)
def sistema():
    datos = [1, 2, 3, 4, 5]
    r = procesar(datos)
    incrementar()
    debug(r)
    print("contador:", contador_global)
    if es_par(r):
        print("es par")
    else:
        print("no es par")
    # más funcionalidad innecesaria
    debug2("terminado")
    debug3(r)
    global total_global
    total_global = r
    print("Total global:", total_global)

# 31: Uso de variables antes de inicializar (potencial bug)
def usar_variable():
    print(valor)
    valor = 10

# 32: Return inconsistente
def funcion_inconsistente(x):
    if x > 0:
        return "positivo"
    elif x < 0:
        return -1
    # falta return para x == 0

# 33: Mutable default argument
def agregar_item(item, lista=[]):
    lista.append(item)
    return lista

# 34: Comparación con 'is' en lugar de '=='
def comparar_strings(s1, s2):
    if s1 is s2:
        return True
    return False

# 35: Uso de range(len()) en lugar de enumerate
def procesar_indices(items):
    for i in range(len(items)):
        print(items[i])

if __name__ == "__main__":
    sistema()
    print("Password:", PASSWORD)  # exponer contraseña
    ejecutar_codigo("print('hola')")  # uso peligroso de eval