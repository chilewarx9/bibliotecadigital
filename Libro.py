#Libro (Clase Hija)

from Material import Material

class Libro(Material):
    """
    Clase Libro que hereda de Material.
    Representa un libro con información específica como número de páginas.
    Relación padre-hijo: Libro ES UN Material (herencia)
    """
    
    def __init__(self, titulo, autor, precio, paginas):
        """
        Constructor de la clase Libro.
        Utiliza super() para llamar al constructor de la clase padre.
        
        Args:
            titulo (str): Título del libro
            autor (str): Autor del libro
            precio (float): Precio del libro
            paginas (int): Número de páginas del libro
        """
        # Llamada al constructor de la clase padre
        super().__init__(titulo, autor, precio)
        self.paginas = paginas
    
    def descripcion(self):
        """
        Sobrescritura del método descripcion() de la clase padre.
        Aquí se aplica POLIMORFISMO: mismo método, comportamiento diferente.
        
        Returns:
            str: Descripción específica del libro incluyendo páginas
        """
        return f"Libro: {self.titulo}, Autor: {self.autor}, Páginas: {self.paginas}"