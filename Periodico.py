#Periodico (Clase Hija)

from Material import Material

class Periodico(Material):
    """
    Clase Periodico que hereda de Material.
    Representa un periódico con información específica como fecha de publicación.
    Relación padre-hijo: Periodico ES UN Material (herencia)
    """
    
    def __init__(self, titulo, autor, precio, fecha_publicacion):
        """
        Constructor de la clase Periodico.
        Utiliza super() para llamar al constructor de la clase padre.
        
        Args:
            titulo (str): Título del periódico
            autor (str): Autor/Editor del periódico
            precio (float): Precio del periódico
            fecha_publicacion (str): Fecha de publicación (formato DD/MM/AAAA)
        """
        # Llamada al constructor de la clase padre
        super().__init__(titulo, autor, precio)
        self.fecha_publicacion = fecha_publicacion
    
    def descripcion(self):
        """
        Sobrescritura del método descripcion() de la clase padre.
        Aquí se aplica POLIMORFISMO: mismo método, comportamiento diferente.
        
        Returns:
            str: Descripción específica del periódico incluyendo fecha de publicación
        """
        return f"Periódico: {self.titulo}, Autor: {self.autor}, Fecha: {self.fecha_publicacion}"