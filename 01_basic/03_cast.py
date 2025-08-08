# Casteo de tipo: es la transformación de un tipo a otro. No hace casteos automáticos, lo que implica que es tipado fuerte.

print("Conversión de tipos")
print(type("100")) #str
print(type(int("100"))) #int

# Es importante tener en cuenta que no puedes sumar un string y un int. TIPADO FUERTE
# print(int("100") + "100") #Typeerror: can only concatenate str (not "int") to str

print("100" + str(100)) #100100. En este caso concatena dos strings. No suma nada.
print(100 + int("100")) #200. Suma dos ints.
print(type(float("3.1416"))) #float
print(type(int(3.1416))) #int (3) Pierdes precisión.

#El único número booleano falso es 0. Todos los demás son 1 =  true.
print(bool(0)) #False
print(bool(-1)) #True

print(bool("")) #False
print(bool(" ")) #True, tiene contenido
print(bool("False")) #True (no es falso, porque tiene contenido)

# No se puede castear un string a un int
print(int("Hola Mundo")) #ValueError: invalid literal for int() with base 10: 'Hola Mundo'

#¿Qué pasa si intento castear un float en un int?
print(int(2.5)) #Elimina el decimal, no redondea!
print(round(2.5)) #redondea a 2
print(round(3.5)) #redondea a 4 Esto es porque redondea hacia el par más cercano! 
                  #De esta forma no comprometes/rompes la distribución estadística, 
                  #favoreciendo X resultados hacia abajo o hacia arriba.
print(round(3.2)) #redondea a 3
print(round(3.7)) #redondea a 4
