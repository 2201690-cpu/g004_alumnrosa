# Ejercicio 9
# Elevar una base al exponente de 6 (que estará dentro de una variable),
# este número el cual su valor estará asignado a una variable y luego restar este
# mismo valor multiplicado por dos (usar pow o **).
# Mostrar el resultado final en pantalla.

base = 3
potencia = pow(base, 6)
resultado = potencia - (potencia * 2)
print("Resultado:", resultado)