# Principal.py - Programa Principal (main)

"""
Programa principal que demuestra el uso del sistema de biblioteca.

Este archivo contiene las acciones principales del programa:
1. Crear una instancia de Biblioteca
2. Crear instancias de diferentes materiales (Libro, Revista, Periodico)
3. Modificar precios usando el setter
4. Agregar materiales a la biblioteca
5. Mostrar el catálogo completo

Conceptos aplicados:
- HERENCIA: Las clases Libro, Revista y Periodico heredan de Material
- ENCAPSULACIÓN: El precio es un atributo privado con métodos get/set
- POLIMORFISMO: Cada clase tiene su propia implementación de descripcion()
- COMPOSICIÓN: La biblioteca contiene materiales
"""

# Importación de todas las clases necesarias
from Material import Material
from Libro import Libro
from Revista import Revista
from Periodico import Periodico
from Biblioteca import Biblioteca

def main():
    """
    Función principal que ejecuta el programa.
    """
    print("SISTEMA DE GESTION DE BIBLIOTECA")
    print("================================")
    
    # 1. Crear una instancia de Biblioteca
    mi_biblioteca = Biblioteca()
    
    # 2. Crear instancias de diferentes materiales
    print("\nCreando materiales...")
    
    # Crear un libro
    libro1 = Libro(
        titulo="Cien anios de soledad",
        autor="Gabriel García Márquez", 
        precio=25.50,
        paginas=471
    )
    
    # Crear una revistas
    revista1 = Revista(
        titulo="National Geographic",
        autor="National Geographic Society",
        precio=8.99,
        edicion=123
    )
    
    # Crear un periódico
    periodico1 = Periodico(
        titulo="El Universal",
        autor="Editorial El Universal",
        precio=2.50,
        fecha_publicacion="15/12/2024"
    )
    
    # 3. Demostrar el uso del setter para modificar precio
    print(f"\nPrecio original del libro: ${libro1.get_precio()}")
    print("Modificando precio del libro...")
    
    # Intentar con precio válido
    if libro1.set_precio(30.00):
        print(f"Nuevo precio del libro: ${libro1.get_precio()}")
    
    # Intentar con precio inválido (para mostrar validación)
    print("Intentando establecer precio negativo...")
    libro1.set_precio(-5.00)  # Esto mostrará error
    
    # 4. Agregar todos los materiales a la biblioteca
    print("\nAgregando materiales a la biblioteca:")
    mi_biblioteca.agregar_material(libro1)
    mi_biblioteca.agregar_material(revista1)
    mi_biblioteca.agregar_material(periodico1)
    
    # 5. Mostrar el catálogo completo
    mi_biblioteca.mostrar_catalogo()
    
    # Demostración adicional de polimorfismo
    print("\n" + "="*50)
    print("DEMOSTRACIÓN DE POLIMORFISMO")
    print("="*50)
    print("Llamando al método descripcion() de cada material:")
    
    materiales_demo = [libro1, revista1, periodico1]
    for material in materiales_demo:
        # Cada objeto ejecuta su propia versión de descripcion()
        # Esto es polimorfismo en acción
        print(f"- {material.descripcion()}")

# Punto de entrada del programa
if __name__ == "__main__":
    main()