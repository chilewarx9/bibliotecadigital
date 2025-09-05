# Clase5.py - Biblioteca

class Biblioteca:
    """
    Clase Biblioteca que gestiona una colección de materiales.
    Utiliza composición: una biblioteca TIENE materiales.
    """
    
    def __init__(self):
        """
        Constructor de la clase Biblioteca.
        Inicializa una lista vacía para almacenar los materiales.
        """
        self.materiales = []  # Lista que almacenará objetos Material y sus subclases
    
    def agregar_material(self, material):
        """
        Método para agregar un material a la biblioteca.
        Acepta cualquier objeto que herede de Material (polimorfismo).
        
        Args:
            material (Material): Objeto de tipo Material o sus subclases
        """
        self.materiales.append(material)
        print(f"Material '{material.titulo}' agregado a la biblioteca.")
    
    def mostrar_catalogo(self):
        """
        Método que muestra todo el catálogo de materiales.
        Recorre la lista de materiales y muestra la descripción y precio de cada uno.
        También calcula y muestra el valor total del catálogo.
        
        Aquí se aplica POLIMORFISMO: cada objeto llama a su propia versión 
        del método descripcion().
        """
        print("\n" + "="*50)
        print("           CATÁLOGO DE LA BIBLIOTECA")
        print("="*50)
        
        if not self.materiales:
            print("La biblioteca está vacía.")
            return
        
        valor_total = 0
        
        for i, material in enumerate(self.materiales, 1):
            # Polimorfismo: cada material ejecuta su propia versión de descripcion()
            print(f"{i}. {material.descripcion()}")
            print(f"   Precio: ${material.get_precio():.2f}")
            print("-" * 40)
            
            # Suma al valor total
            valor_total += material.get_precio()
        
        print(f"\nVALOR TOTAL DEL CATÁLOGO: ${valor_total:.2f}")
        print("="*50)