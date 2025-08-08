###
# Python tiene distintos tipos de datos. Estos son los tipos más comunes:
#   - int: enteros
#   - float: decimales
#   - complex: números complejos
#   - str: cadenas de caracteres
#   - bool: booleanos
#   - NoneType: none
#   - list: listas
#   - set: conjuntos
#   - tuple: tuplas
#   - dict: diccionarios
#   - range: rangos
#
# Si encuentro un dato que no se que tipo es, puedo usar el método type() para saberlo.
#
###

print("int: ")
print(-10)
print(0)
print(10)
print(100000000000000000000000000)

print(type(-10))
print(type(0))
print(type(10))
print(type(100000000000000000000000000))

print("float: ")
print(-10.0)
print(0.0)
print(10.0)
print(100000000000000000000000000.00)
print(1e3) # 1e3 es 1000

print(type(-10))
print(type(0))
print(type(10))
print(type(100000000000000000000000000))
print(type(1e3))

print("complex: ")
print(1+2j) # El 1 es un número real y el 2 es un número imaginario

print("str: ")
print("Hola")
print(type("")) #string
print("123")
print("""
Esto es una cadena multilinea
""")

print("bool: ")
print(True)
print(type(False))
print(type(1>2)) #false
print(1>2) #false

#NoneType implica que no hay ningún valor. No existe el null ni el undefined.
print("NoneType: ")
print(None)
print(type(None)) #NoneType
