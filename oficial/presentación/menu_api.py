"""Menús para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

from auxiliares import grupos
from presentación.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)
from presentación.presentacion_comments import (
    obtener_comentarios,
    obtener_comentario_por_id,
    crear_comentario,
    actualizar_comentario,
    eliminar_comentario
)
from presentación.presentacion_albums import (
    obtener_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album
)
from presentación.presentacion_todos import (
    obtener_todos,
    obtener_todo_por_id,
    crear_todo,
    actualizar_todo,
    eliminar_todo
)
from presentación.presentacion_photos import (
    obtener_fotos,
    obtener_foto_por_id,
    crear_foto,
    actualizar_foto,
    eliminar_foto
)
from presentación.presentacion_users import (
    obtener_usuarios,
    obtener_usuario_por_id,
    crear_usuario,
    actualizar_usuario,
    eliminar_usuario
)


def _ejecutar_submenu(titulo, acciones):
    """Muestra un submenú CRUD y ejecuta la opción elegida hasta volver."""
    while True:
        print(f"\n=== Operaciones de {titulo} ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print("Opción no válida. Intente nuevamente.")


def menu_posts():
    """Solicita y ejecuta una operación GET o CRUD para el grupo posts."""
    _ejecutar_submenu("posts", {
        "1": ("GET (todas)", obtener_posts),
        "2": ("GET por ID", obtener_post_por_id),
        "3": ("POST", crear_post),
        "4": ("PUT", actualizar_post),
        "5": ("DELETE", eliminar_post),
    })


def menu_comments():
    """Solicita y ejecuta una operación GET o CRUD para el grupo comments."""
    _ejecutar_submenu("comments", {
        "1": ("GET (todos)", obtener_comentarios),
        "2": ("GET por ID", obtener_comentario_por_id),
        "3": ("POST", crear_comentario),
        "4": ("PUT", actualizar_comentario),
        "5": ("DELETE", eliminar_comentario),
    })


def menu_albums():
    """Solicita y ejecuta una operación GET o CRUD para el grupo albums."""
    _ejecutar_submenu("albums", {
        "1": ("GET (todos)", obtener_albums),
        "2": ("GET por ID", obtener_album_por_id),
        "3": ("POST", crear_album),
        "4": ("PUT", actualizar_album),
        "5": ("DELETE", eliminar_album),
    })


def menu_todos():
    """Solicita y ejecuta una operación GET o CRUD para el grupo todos."""
    _ejecutar_submenu("todos", {
        "1": ("GET (todos)", obtener_todos),
        "2": ("GET por ID", obtener_todo_por_id),
        "3": ("POST", crear_todo),
        "4": ("PUT", actualizar_todo),
        "5": ("DELETE", eliminar_todo),
    })


def menu_photos():
    """Solicita y ejecuta una operación GET o CRUD para el grupo photos."""
    _ejecutar_submenu("photos", {
        "1": ("GET (todas)", obtener_fotos),
        "2": ("GET por ID", obtener_foto_por_id),
        "3": ("POST", crear_foto),
        "4": ("PUT", actualizar_foto),
        "5": ("DELETE", eliminar_foto),
    })


def menu_users():
    """Solicita y ejecuta una operación GET o CRUD para el grupo users."""
    _ejecutar_submenu("users", {
        "1": ("GET (todos)", obtener_usuarios),
        "2": ("GET por ID", obtener_usuario_por_id),
        "3": ("POST", crear_usuario),
        "4": ("PUT", actualizar_usuario),
        "5": ("DELETE", eliminar_usuario),
    })


def menu_principal():
    """Solicita y devuelve un grupo de datos de JSONPlaceholder."""
    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")

        seleccion = input("Seleccione el grupo de datos [1-6]: ").strip()
        if seleccion in grupos:
            grupo = grupos[seleccion]
            print(f"Grupo seleccionado: {grupo}")
            if grupo == "posts":
                menu_posts()
                continue
            elif grupo == "comments":
                menu_comments()
                continue
            elif grupo == "albums":
                menu_albums()
                continue
            elif grupo == "todos":
                menu_todos()
                continue
            elif grupo == "photos":
                menu_photos()
                continue
            elif grupo == "users":
                menu_users()
                continue
            else:
                print(
                    f"Las operaciones para '{grupo}' deben ser implementadas "
                    "por los estudiantes."
                )
            return grupo

        print("Opción no válida. Intente nuevamente.")