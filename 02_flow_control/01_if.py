# Sentencias condicionales (if, elif, else) Permiten ejecutar bloques de código en función de una condición.
# OJO que antes de una afirmación tienes que poner una tabulación para que sea reconocida como una sentencia.

import os
os.system("clear")

age = 18

if age >= 18:
    print("Eres mayor de edad")
elif age < 0:
    print("No me lies, no puedes ser menor de 0 años")
else:
    print("Eres menor de edad")


if age >= 18:
    print("Eres mayor de edad")
print("Esta línea está fuera de la sentencia if, se ejecutará sí o sí")

# Operadores lógicos
# and, or, not

# and: True si ambos son verdaderos
age = 18
tiene_carnet = True

if age >= 18 and age < 30:
    print("Eres mayor de edad y menor de 30 años")

# or: True si al menos uno es verdadero
if age <= 18 or tiene_carnet:
    print("Eres menor de 18 años o tienes un carnet")
    
# not: True si es falso
if not tiene_carnet:
    print("No tienes carnet, no puedes conducir")

#Condicionales anidados: 
# Cuando en una sentencia if se encuentra otra sentencia if

edad = 18
tienes_dinero = True

if age >= 18:
    if tienes_dinero:
        print("Eres mayor de edad y tienes dinero, puedes entrar a la disco")
    else:
        print("Si no compras entrada no puedes entrar a la disco")
else: 
    print("No puedes entrar a la disco, eres menor.")