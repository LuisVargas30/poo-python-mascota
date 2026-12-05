class Mascota:
    def __init__(self, nombre, especie, edad, peso):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.peso = peso
        self.vacunado = False

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")
        print("Peso:", self.peso, "kg")
        if self.vacunado:
            print("Vacunado: Si")
        else:
            print("Vacunado: No")
        print("-----------------------")

    def vacunar(self):
        self.vacunado = True
        print(self.nombre, "ya fue vacunado.")

    def cambiar_peso(self, nuevo_peso):
        self.peso = nuevo_peso
        print("Nuevo peso de", self.nombre, ":", self.peso, "kg")


# Creacion de los objetos
mascota1 = Mascota("Tigre", "Gato", 3, 4.5)
mascota2 = Mascota("Pantera", "Gato", 2, 4.1)

# Probando los metodos
mascota1.mostrar_datos()
mascota1.vacunar()
mascota1.cambiar_peso(4.7)
mascota1.mostrar_datos()

mascota2.mostrar_datos()
mascota2.vacunar()
mascota2.mostrar_datos()
