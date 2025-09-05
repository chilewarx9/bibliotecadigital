#Material (Clase Padre)

class Material:
    """
    Clase base Material que representa cualquier material de biblioteca.
    Esta es la clase padre de la que heredarán Libro, Revista y Periodico.
    """
    
    def __init__(self, titulo, autor, precio):
        """
        Constructor de la clase Material.
        
        Args:
            titulo (str): Título del material
            autor (str): Autor del material  
            precio (float): Precio del material
        """
        self.titulo = titulo
        self.autor = autor
        self.__precio = precio  # Atributo encapsulado (privado)
    
    def get_precio(self):
        """
        Getter para obtener el precio del material.
        
        Returns:
            float: El precio actual del material
        """
        return self.__precio
    
    def set_precio(self, nuevo_precio):
        """
        Setter para modificar el precio del material.
        Solo permite cambios si el nuevo precio es mayor que 0.
        
        Args:
            nuevo_precio (float): El nuevo precio a asignar
        
        Returns:
            bool: True si se cambió el precio, False si no
        """
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
            return True
        else:
            print("Error: El precio debe ser mayor que 0")
            return False
    
    def descripcion(self):
        """
        Método que devuelve una descripción general del material.
        Este método será sobrescrito por las clases hijas (polimorfismo).
        
        Returns:
            str: Descripción del material
        """
        return f"Material: {self.titulo}, Autor: {self.autor}"