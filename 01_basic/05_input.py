#Función input() permite pedir datos al usuario por consola y almacenarlos en una variable.

print("Ingrese su nombre:")
nombre = input()
print(f"Hola {nombre}, encantado de conocerte!")

#Se puede hacer lo mismo, pero de otra forma:

edad = input("Qué edad tiene?\n") #En este caso la respuesta irá a continuación sin ningún tipo de separados a la pregunta. Añade /n
print(f"Solo {edad}? ¡Qué joven!")

#OJO que las respuestas del usuario siempre son cadenas de caracteres, por lo que si quieres hacer un cálculo, 
# debes convertirlos/castearlos a números. Para ello, usamos la función int() o float().

#Si quieres más de una respuesta por parte del usuario, por ejemplo ciudad y CP, puedes hacer lo siguiente:

ciudad, cp = input("Ingrese su ciudad y su código postal:\n").split()
print(f"Eres de {ciudad}, y tu código postal es {cp}")  