# Ejercicio 13
# Crea un programa que convierta una temperatura en grados Celsius a Fahrenheit.
# Fórmula: F = (C * 9)/5 + 32
# Deberá imprimir algo como lo siguiente:
# La temperatura en °C: 30
# Temperatura en Fahrenheit: 86.00
# Realizarlo con dos distintos datos para la temperatura en Celsius.

celsius1 = 30
celsius2 = 15

fahrenheit1 = (celsius1 * 9)/5 + 32
fahrenheit2 = (celsius2 * 9)/5 + 32

print(f"La temperatura en °C: {celsius1}")
print(f"Temperatura en Fahrenheit: {fahrenheit1:.2f}")
print(f"La temperatura en °C: {celsius2}")
print(f"Temperatura en Fahrenheit: {fahrenheit2:.2f}")