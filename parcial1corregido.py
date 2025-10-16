class Usuario:
         def __init__ (self, nomusuario ,correo, contrasena):
            self.nomusuario= nomusuario
            self._correo = correo
            self._contrasena = contrasena
            print (f" usuario: {self.nomusuario}")

         def pedir_libro(self, biblioteca, nomlibro, cantidad=1):
            biblioteca.prestar_libro(nomlibro, cantidad)
            self.libros_prestados[nomlibro] = self.libros_prestados.get(nomlibro, 0) + cantidad
            print(f" {self.nomusuario} pide {cantidad} de '{nomlibro}'.")
         def devolver_libro(self, biblioteca, nomlibro, cantidad=1):
            biblioteca.devolver_libro(nomlibro, cantidad)
            self.libros_prestados[nomlibro] -= cantidad
            if self.libros_prestados[nomlibro] == 0:
            del self.libros_prestados[nomlibro]
            print(f"{self.nomusuario} devuelve {cantidad} de '{nomlibro}'.")

class Libros:
         def __init__ (self):
                self.romace = "romance"
                self.ficcion= "ficcion"
                self.terror= "terror"
                  self.categorias=[self.romance, self.ficcion, self.terror]
            print ("categorias")

class Biblioteca:
   def __init__(self):
        self.inventario = {} 
        print("biblioteca")
    def agregar_libro_nuevo(self, nomlibro, categoria, cantidad):
        self.inventario[nomlibro] = {
            'categoria': categoria,
            'cantidad_inicial': cantidad
        }
        print(f"Libro '{nomlibro}' ({categoria}) ingresado con {cantidad}")
    def mostrar_inventario(self):
        print("inventario")
        for nomlibro, detalles in self.inventario.items():
            print(f"  '{nomlibro}' ({detalles['categoria']}) - Cantidad Inicial: {detalles['cantidad_inicial']}")
    def prestar_libro(self, nomlibro, cantidad):
        return True
    def devolver_libro(self, nomlibro, cantidad):
        return True


def menu():
         print (" registar usuario")
         print (" registar nuevos libros")
             categorias = Libros()
         print(f"Categorías disponibles: {', '.join(categorias.categorias_list)}")

if __name__ == "__main__":
    menu()