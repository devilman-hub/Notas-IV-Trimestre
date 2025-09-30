class Bebida:
    def __init__(self, nombre, tamaño):
        self.nombre = nombre
        self.tamaño = tamaño
        
        def describir(self):
            print("Bebida: {self.nombre}, Tamaño: {self.tamaño}")

class Cafe(Bebida):
    def _init_ (self, nombre, tamaño, tipo_grano):
        super().__init__(nombre, tamaño)
        self.tipo_grano = tipo_grano

    def preparar(self):
        print("Preparando café: {self.nombre} con grano {self.tipo_grano} ... ")


class Té(Bebida):
    def __init__(self, nombre, tamaño, tipo_hoja):
        super().__init__(nombre, tamaño)
        self.tipo_hoja = tipo_hoja

    def preparar(self):
        print("Preparando té: {self.nombre} con hoja {self.tipo_hoja}")