from libreria import agregar_libro, listar_libros, libros_por_autor, existe_libro

# Añade una colección de libros
libros = [
    agregar_libro("Cien años de soledad", "Gabriel García Márquez"),
    agregar_libro("El amor en los tiempos del cólera", "Gabriel García Márquez"),
    agregar_libro("Rayuela", "Julio Cortázar")
]

# Muestra la colección de libros creada
print(listar_libros(libros))

# Busca un libro por el autor
print(libros_por_autor(libros, "Gabriel García Márquez"))

# Verifica si un libro está disponible
print(existe_libro(libros, "Rayuela"))