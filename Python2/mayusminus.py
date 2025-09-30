""" nombre = "juan perez"
print(nombre.upper())      # JUAN PEREZ
print(nombre.lower())      # juan perez
print(nombre.capitalize()) # Juan perez
print(nombre.title())      # Juan Perez
 """

#Ejercicio #1 - Nombre de la Persona en Mayus, Minus y Mayus al principio.

""" nombre = str(input("Introduce tu nombre: "))
print(nombre.upper())
print(nombre.lower())
print(nombre.capitalize()) """


#Ejercicio 2 - Conteo de cantidad de las letras según sea la frase.

""" frase = str(input("Escriba una frase que rime con la letra 'a': "))
print(frase.count("a"))
 """

#Ejercicio 3 - Eliminar espacios iniciales y finales de una cadena.

""" frase = "  Hola, Julio. ¿Cómo estás? Espero que muy muy bien.  "
print(frase.strip()) """


#Ejercicio 4 - Una oración mostrando cada palabra en una lista con split().

""" oracion = str(input("Escriba una oración: "))
print(oracion.split(" ")) """


#Ejercicio 5 - Solicitar texto y reemplazar con '@'.

""" texto = str(input("Ingresar texto: "))
print(texto.replace("a", "@")) 
 """

#Ejercicio 6 - Pedir una palabra y verificar si es un palíndromo (se lee igual de izquierda a derecha)

def palíndromo(palabra):
    palabra = palabra.lower().replace(" ", "")
    return palabra == palabra[::-1]

entrada = input("Escribe una palabra: ")
if palíndromo(entrada):
    print("Es un palíndromo. ")
else:
    print("Palabra incorrecta. Intenta nuevamente.")



#Ejercicio 7 - 

