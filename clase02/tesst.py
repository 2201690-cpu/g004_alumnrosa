"""
Requisitos:

1. Crear 2 variables enteras, 2 variables flotantes, 2 variables string, 1 variable string que contiene
valor numérico y una variable boolean
2. Obtener y mostrar la suma de una variable entera con la variable numérica.
3. Obtener y mostrar la suma de las 2 variables enteras más la variable string numérica
 y la variable flotante
 4. Obtener y mostrar el módulo de las variables enteras: %
 5. Obtener y mostrar el resultado de la parte entera de los variables enteras: //
6. Obtener una potencia usando una de las variables flotantes y
 la variable entera como potencia

"""
from operator import truediv

var_1 = 4
var_2 = 2
var_3 = 0.5
var_4 = 0.1
var_5 = "ana"
var_6 = "prado"
var_7 = 18
es_mayor_de_edad = True
print(var_1, var_2, var_3, var_4, var_5, var_6, var_7, es_mayor_de_edad)
suma_1 = var_1 + int(var_7)
if var_7 > 17:
  print("es mayor de edad")
print(suma_1)
suma_2 = var_1 + var_2 + int(var_7) + var_3
print(suma_2)
modulo_variab_entera = var_1 % var_2
print(modulo_variab_entera)
division_entera = var_1 // var_2
print(division_entera)
potencia = var_3 ** var_2
print(potencia)

"""
"""

tiene_licencia = True
if tiene_licencia:
    print("puedes manejar")
else:
    print("no puede manejar")
usuario = "Ana"
contraseña = "1234"

if usuario == "Ana" and contraseña == "1234":
    print("Acceso permitido")
else:
    print("Acceso denegado")




