# Clase que representa un estudiante

class Estudiante:

    # Constructor
    def __init__(self, nombre, carrera, edad):
        self.nombre = nombre
        self.carrera = carrera
        self.edad = edad

    # Método para mostrar información
    def mostrar_datos(self):
         print("Nombre:", self.nombre)
         print("Carrera:", self.carrera)
         print("Edad:", self.edad)

    # Método para estudiar
    def estudiar(self):
        print(self.nombre, "está estudiando Programación Orientada a Objetos.")


# Creación de objetos

estudiante1 = Estudiante("Pamela Guamba", "Tecnologías de la Información", 22)

estudiante2 = Estudiante("Carlos Pérez", "Sistemas", 20)


# Uso de los métodos

print("DATOS DEL ESTUDIANTE 1")
estudiante1.mostrar_datos()
estudiante1.estudiar()

print("\nDATOS DEL ESTUDIANTE 2")
estudiante2.mostrar_datos()
estudiante2.estudiar()





