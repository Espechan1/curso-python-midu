# Variables: Sirven para guardar valores. Pueden ser de cualquier tipo.
# Para asignar un valor a una variable, usamos el nombre seguido del operador = y el valor. Ni punto y coma. Ni nada.
# Para acceder al valor de una variable, usamos el nombre de la variable.
# No hace falta decirle el tipo de la variable, Python lo sabe.

mi_nombre = "Esperanza"
print(mi_nombre) #Esperanza

#Se pueden reasignar valores a variables en tiempo de ejecución, independientemente de su tipo.
mi_nombre = "Esperanza Pérez Alfocea"
print(mi_nombre) #Esperanza Pérez Alfocea

#Respecto al tipado dinámico, el tipo depende del valor asignado a la variable. Por poner un ejemplo, tenemos:

print (type(mi_nombre)) #str
mi_nombre = 2
print (type(mi_nombre)) #int

#Respecto al tipado fuerte, no se puede hacer esto: 
# print(“10” + 2) Daría error.

#Hay una cosa que existe desde la versión 3.6 en Python que son las cadenas literales formateadas (formated string literal o 
# F-strings) Ejemplo: 
mi_edad = 35
print(f"Hola {mi_nombre}, tengo {mi_edad} años") #Hola Esperanza, tengo 35 años
#Lo que hay entre llaves es una evaluación, es decir que podría incluso hacer una suma {mi_edad + 5}
#Esto significa que cualquier expresión que se pueda evaluar puede estar entre las llaves de una Fstring.

#No recomendada forma de asignar valores a variables, pero es posible:
name, age, city = "Esperanza", 35, "Palma"

#Convenciones de nombres de variables:
mi_novio = "Gori" #snake_case
novio = "Gori" #PascalCase
#1. No se pueden usar nombres de variables que comiencen con números. 7654_var = 1 es un error.
#2. No se pueden usar nombres de variables que comiencen con un guión bajo. _variable = a es un error.