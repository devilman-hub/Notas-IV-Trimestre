#Ejercicio #1 de Tres clases (Perro, Gato y Pájaro) que tengan un método hablar(). Haz una lista de animales e itérala llamando a hablar().
#Classes Funcionales (class).

""" class Animal:
    def hablar(self):
        print("El animal hace un sonido")

class Perro(Animal):
    def hablar(self):
        print("¡Guau!")

class Gato(Animal):
    def hablar(self):
        print("¡Miau!")

        
class Pájaro(Animal):
    def hablar(self):
        print("¡Chirp!")

for a in [Perro(), Gato(), Pájaro()]:
    a.hablar() """


#Ejercicio #2 de Implementar una función sonido(animal) que reciba cualquier objeto con método hablar() y lo ejecute.
#Funciones (def).


class Animal:
    def hablar(self):
        print("El animal hace un sonido.")


class Perro(Animal):
    def hablar(self):
        print("Perro: ¡Guau!")


class Gato(Animal):
    def hablar(self):
        print("Gato: ¡Miau!")


class Pájaro(Animal):
    def hablar(self):
        print("Pájaro: ¡Chirp, Chirp!")


def sonido(Animal):
    Animal.hablar()


for a in [Perro(), Gato(), Pájaro()]:
    a.hablar()

    