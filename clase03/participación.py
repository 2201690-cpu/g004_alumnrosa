"""
Lista de python - Participación
"""
"""
Requisitos:
- Crear dos listas vacías
- Agregar los datos de nombre, apellido paterno, edad y profesión para ambas listas
- Obtener y mostrar la suma de las edades de ambas listas
- Sumar las listas y mostrar el resultado en la terminar
- Mostrar de forma inversa la suma de ambas listas
- Actualizar la nueva lista eliminando la edad de la primera y el apellido del segundo
(Utilizar cualquiera de los métodos de eliminación)
- Actualizar la profesión del segundo usuario
"""

"""
Actualización de valores por índice en la lista
usuario_2[2] = 35
usuario_1[0] = "Mario" 
print(usuario_2)
print(usuario_1)
"""


"""
Hora de entrega máxima: 6:00 pm
Correo: docente.cerseu.unmsm@gmail.com
Asunto: Participación a práctica 02
Adjuntar su archivo .py con su solución
"""
""" 


"""
lista_1 = []
lista_2 = []
print("mi lista_1 contiene los valores: {}".format(lista_1))
print("mi lista_2 contiene los valores: {}".format(lista_2))

""" agregar datos"""
lista_1.append("Joel")
lista_1.append("Flores")
lista_1.append(20)
lista_1.append("administrador")
lista_2.append("Hilda")
lista_2.append("Horna")
lista_2.append(45)
lista_2.append("periodista")
print("La lista 1: {}".format(lista_1))
print("La lista 2: {}".format(lista_2))

""" suma de listas """
Edad_1 = [20]
Edad_2 = [45]

suma_listas = Edad_1 + Edad_2
print("La suma de listas: {}".format(suma_listas))

suma_listas = lista_1 + lista_2
print( "La lista suma es: {}".format(suma_listas))
suma_listas.reverse()
print("La lista reversa: {}".format(suma_listas))
"""Forma inversa"""
lista_1.reverse()
lista_2.reverse()
print("La lista actualizada es: {}".format(lista_1))
print("La lista actualizada es: {}".format(lista_2))

""" actualizar lista """
lista1 = ['Joel', 'Flores', 20, 'administrador']
lista2 = ['Hilda', 'Horna', 45, 'periodista']

del lista1[2]
print("La lista actual es: {}".format(lista1))
del lista2[1]
print("La lista actual es: {}".format(lista2))



