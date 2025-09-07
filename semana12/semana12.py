import uuid


class Libro:
    """
    Clase para representar un libro.
    Utiliza una tupla para el título y el autor, asegurando su inmutabilidad.
    """

    def __init__(self, titulo: str, autor: str, categoria: str, isbn: str):
        self.datos_libro = (titulo, autor)
        self.categoria = categoria
        self.isbn = isbn

    @property
    def titulo(self):
        """Devuelve el título del libro."""
        return self.datos_libro[0]

    @property
    def autor(self):
        """Devuelve el autor del libro."""
        return self.datos_libro[1]

    def __repr__(self):
        return f"Libro(titulo='{self.titulo}', autor='{self.autor}', categoria='{self.categoria}', isbn='{self.isbn}')"


class Usuario:
    """
    Clase para representar un usuario de la biblioteca.
    """

    def __init__(self, nombre: str):
        self.nombre = nombre
        # Generamos un ID de usuario único al crear el objeto.
        self.id_usuario = str(uuid.uuid4())
        # Una lista para llevar un registro de los libros que el usuario ha prestado.
        self.libros_prestados = []

    def __repr__(self):
        return f"Usuario(nombre='{self.nombre}', id_usuario='{self.id_usuario}')"


class Biblioteca:
    """
    Clase principal que gestiona todas las operaciones de la biblioteca.
    """

    def __init__(self):
        # Usamos un diccionario para un acceso eficiente por ISBN.
        self.libros_disponibles = {}
        # Un conjunto para asegurar la unicidad de los IDs de usuario.
        self.usuarios_registrados = set()
        # Un diccionario para mapear IDs de usuario a objetos de usuario para búsquedas rápidas.
        self.usuarios_por_id = {}
        # Historial de préstamos, un diccionario que mapea el ID del usuario con una lista de libros prestados.
        self.historial_prestamos = {}

    def anadir_libro(self, libro: Libro):
        """Añade un libro a la colección de la biblioteca."""
        if libro.isbn in self.libros_disponibles:
            print(f"Error: El libro con ISBN {libro.isbn} ya existe en la biblioteca.")
        else:
            self.libros_disponibles[libro.isbn] = libro
            print(f"Libro '{libro.titulo}' de {libro.autor} añadido exitosamente.")

    def quitar_libro(self, isbn: str):
        """Quita un libro de la biblioteca usando su ISBN."""
        if isbn in self.libros_disponibles:
            del self.libros_disponibles[isbn]
            print(f"Libro con ISBN {isbn} quitado exitosamente.")
        else:
            print(f"Error: No se encontró un libro con ISBN {isbn} para quitar.")

    def registrar_usuario(self, usuario: Usuario):
        """Registra un nuevo usuario en el sistema."""
        if usuario.id_usuario in self.usuarios_registrados:
            print(f"Error: El usuario con ID {usuario.id_usuario} ya está registrado.")
        else:
            self.usuarios_registrados.add(usuario.id_usuario)
            self.usuarios_por_id[usuario.id_usuario] = usuario
            self.historial_prestamos[usuario.id_usuario] = []
            print(f"Usuario '{usuario.nombre}' registrado exitosamente con ID {usuario.id_usuario}.")

    def dar_de_baja_usuario(self, id_usuario: str):
        """Da de baja a un usuario del sistema."""
        if id_usuario in self.usuarios_registrados:
            self.usuarios_registrados.remove(id_usuario)
            del self.usuarios_por_id[id_usuario]
            if id_usuario in self.historial_prestamos:
                del self.historial_prestamos[id_usuario]
            print(f"Usuario con ID {id_usuario} dado de baja exitosamente.")
        else:
            print(f"Error: No se encontró un usuario con ID {id_usuario} para dar de baja.")

    def prestar_libro(self, id_usuario: str, isbn: str):
        """Presta un libro a un usuario si está disponible."""
        if id_usuario not in self.usuarios_por_id:
            print(f"Error: El usuario con ID {id_usuario} no está registrado.")
            return

        if isbn not in self.libros_disponibles:
            print(f"Error: El libro con ISBN {isbn} no está disponible para préstamo.")
            return

        usuario = self.usuarios_por_id[id_usuario]
        libro = self.libros_disponibles[isbn]

        usuario.libros_prestados.append(libro)
        self.historial_prestamos[id_usuario].append(libro)
        # Eliminamos el libro de la colección de disponibles.
        del self.libros_disponibles[isbn]
        print(f"Libro '{libro.titulo}' prestado a '{usuario.nombre}'.")

    def devolver_libro(self, id_usuario: str, isbn: str):
        """Permite a un usuario devolver un libro."""
        if id_usuario not in self.usuarios_por_id:
            print(f"Error: El usuario con ID {id_usuario} no está registrado.")
            return

        usuario = self.usuarios_por_id[id_usuario]
        libro_a_devolver = None

        # Buscamos el libro en la lista de préstamos del usuario.
        for libro in usuario.libros_prestados:
            if libro.isbn == isbn:
                libro_a_devolver = libro
                break

        if libro_a_devolver:
            usuario.libros_prestados.remove(libro_a_devolver)
            self.libros_disponibles[isbn] = libro_a_devolver
            print(f"Libro '{libro_a_devolver.titulo}' devuelto exitosamente por '{usuario.nombre}'.")
        else:
            print(f"Error: El libro con ISBN {isbn} no se encontró en la lista de préstamos de '{usuario.nombre}'.")

    def buscar_libros(self, criterio: str, valor: str):
        """
        Busca libros por título, autor o categoría.
        La búsqueda no distingue entre mayúsculas y minúsculas.
        """
        resultados = []
        criterio = criterio.lower()
        valor = valor.lower()

        libros_a_buscar = list(self.libros_disponibles.values())
        # Incluimos los libros prestados en la búsqueda
        for usuario_id in self.historial_prestamos:
            libros_a_buscar.extend(self.usuarios_por_id[usuario_id].libros_prestados)

        for libro in libros_a_buscar:
            if criterio == "titulo" and valor in libro.titulo.lower():
                resultados.append(libro)
            elif criterio == "autor" and valor in libro.autor.lower():
                resultados.append(libro)
            elif criterio == "categoria" and valor in libro.categoria.lower():
                resultados.append(libro)

        # Eliminamos duplicados en caso de que un libro aparezca en ambas listas
        resultados_unicos = list(dict.fromkeys(resultados))
        return resultados_unicos

    def listar_libros_prestados(self, id_usuario: str):
        """Muestra los libros que un usuario tiene actualmente prestados."""
        if id_usuario not in self.usuarios_por_id:
            print(f"Error: No se encontró el usuario con ID {id_usuario}.")
            return

        usuario = self.usuarios_por_id[id_usuario]
        if not usuario.libros_prestados:
            print(f"El usuario '{usuario.nombre}' no tiene libros prestados en este momento.")
        else:
            print(f"Libros actualmente prestados a '{usuario.nombre}':")
            for libro in usuario.libros_prestados:
                print(f" - '{libro.titulo}' por {libro.autor}")


# --- Bloque de pruebas para demostrar las funcionalidades ---

if __name__ == "__main__":
    print("--- Inicializando el sistema de biblioteca digital ---")
    mi_biblioteca = Biblioteca()
    print("-" * 50)

    # Añadir algunos libros
    print("--- 1. Añadiendo libros al catálogo ---")
    libro1 = Libro("El laberinto de la soledad", "Octavio Paz", "Ensayo", "978-9681600494")
    libro2 = Libro("Rayuela", "Julio Cortázar", "Novela", "978-8437604942")
    libro3 = Libro("Cien años de soledad", "Gabriel García Márquez", "Novela", "978-8420471839")
    mi_biblioteca.anadir_libro(libro1)
    mi_biblioteca.anadir_libro(libro2)
    mi_biblioteca.anadir_libro(libro3)
    print("-" * 50)

    # Registrar usuarios
    print("--- 2. Registrando nuevos usuarios ---")
    usuario_ana = Usuario("Ana García")
    usuario_luis = Usuario("Luis Pérez")
    mi_biblioteca.registrar_usuario(usuario_ana)
    mi_biblioteca.registrar_usuario(usuario_luis)
    print("-" * 50)

    # Prestar un libro a Ana
    print("--- 3. Prestando un libro a un usuario ---")
    mi_biblioteca.prestar_libro(usuario_ana.id_usuario, libro1.isbn)
    # Intentar prestar un libro que no existe
    mi_biblioteca.prestar_libro(usuario_ana.id_usuario, "999-999-999-9")
    print("-" * 50)

    # Listar los libros que tiene Ana
    print("--- 4. Listando los libros prestados a Ana ---")
    mi_biblioteca.listar_libros_prestados(usuario_ana.id_usuario)
    print("-" * 50)

    # Devolver el libro
    print("--- 5. Devolviendo el libro 'El laberinto de la soledad' ---")
    mi_biblioteca.devolver_libro(usuario_ana.id_usuario, libro1.isbn)
    print("-" * 50)

    # Listar libros prestados de nuevo
    print("--- 6. Verificando que Ana ya no tiene libros prestados ---")
    mi_biblioteca.listar_libros_prestados(usuario_ana.id_usuario)
    print("-" * 50)

    # Buscar libros en el catálogo
    print("--- 7. Buscando libros por autor y categoría ---")
    resultados_autor = mi_biblioteca.buscar_libros("autor", "Octavio Paz")
    print(f"Resultados de búsqueda por autor 'Octavio Paz': {resultados_autor}")

    resultados_categoria = mi_biblioteca.buscar_libros("categoria", "Novela")
    print(f"Resultados de búsqueda por categoría 'Novela': {resultados_categoria}")

    resultados_titulo_parcial = mi_biblioteca.buscar_libros("titulo", "soledad")
    print(f"Resultados de búsqueda por título 'soledad': {resultados_titulo_parcial}")
    print("-" * 50)

    # Dar de baja a un usuario
    print("--- 8. Dando de baja al usuario Luis ---")
    mi_biblioteca.dar_de_baja_usuario(usuario_luis.id_usuario)
    # Intentar buscar a Luis
    print(f"¿Luis sigue registrado? {usuario_luis.id_usuario in mi_biblioteca.usuarios_registrados}")
    print("-" * 50)

    # Quitar un libro
    print("--- 9. Quitando el libro 'Rayuela' ---")
    mi_biblioteca.quitar_libro(libro2.isbn)
    print(f"¿'Rayuela' sigue en el catálogo? {libro2.isbn in mi_biblioteca.libros_disponibles}")
    print("-" * 50)
