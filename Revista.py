# Clase3.py - Revista (Clase Hija)

from Material import Material

class Revista(Material):
    """
    Clase Revista que hereda de Material.
    Representa una revista con información específica como número de edición.
    Relación padre-hijo: Revista ES UN Material (herencia)
    """
    
    def __init__(self, titulo, autor, precio, edicion):
        """
        Constructor de la clase Revista.
        Utiliza super() para llamar al constructor de la clase padre.
        
        Args:
            titulo (str): Título de la revista
            autor (str): Autor/Editor de la revista
            precio (float): Precio de la revista
            edicion (int): Número de edición de la revista
        """
        # Llamada al constructor de la clase padre
        super().__init__(titulo, autor, precio)
        self.edicion = edicion
    
    def descripcion(self):
        """
        Sobrescritura del método descripcion() de la clase padre.
        Aquí se aplica POLIMORFISMO: mismo método, comportamiento diferente.
        
        Returns:
            str: Descripción específica de la revista incluyendo edición
        """
        return f"Revista: {self.titulo}, Autor: {self.autor}, Edición: {self.edicion}"