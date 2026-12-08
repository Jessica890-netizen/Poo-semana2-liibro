class Libro:
    def __init__(self, titulo, autor, paginas, disponible=True):
        # Atributos del objeto Libro (4 atributos)
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.disponible = disponible

    # Método 1: muestra la información del libro
    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "Prestado"
        print(f"Título: {self.titulo} | Autor: {self.autor} | Páginas: {self.paginas} | Estado: {estado}")

    # Método 2: presta el libro si está disponible
    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"Se ha prestado '{self.titulo}'.")
        else:
            print(f"No se puede prestar '{self.titulo}', ya está prestado.")

    # Método 3: devuelve el libro
    def devolver(self):
        self.disponible = True
        print(f"Se ha devuelto '{self.titulo}' y está disponible nuevamente.")


# Creación de 2 objetos diferentes de la clase Libro
libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
libro2 = Libro("Programación en Python", "Ana López", 280, disponible=False)

# Ejecución y prueba de métodos en ambos objetos
libro1.mostrar_informacion()
libro2.mostrar_informacion()

libro1.prestar()
libro1.prestar()
libro2.devolver()

libro1.mostrar_informacion()
libro2.mostrar_informacion()