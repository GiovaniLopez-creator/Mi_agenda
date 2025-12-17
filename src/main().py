from agenda.Agenda import Agenda
from agenda.Contacto import Contacto

def mostrar_menu():
    print("\n============================")
    print("        A G E N D A")
    print("============================")
    print("1) Agregar contacto")
    print("2) Listar contactos")
    print("3) Buscar por nombre")
    print("4) Actualizar contacto")
    print("5) Borrar contacto")
    print("6) Salir")
    print("============================")


def opcion_agregar(agenda):
    nombre = input("Nombre: ").strip()
    telefono = input("Teléfono: ").strip()
    email = input("Email: ").strip()

    contacto = Contacto(nombre, telefono, email)
    agenda.agregar_contacto(contacto)
    print("✔ Contacto agregado con éxito.")


def opcion_listar(agenda):
    print("\nContactos guardados:")
    agenda.mostrar_contactos()


def opcion_buscar(agenda):
    nombre = input("Ingrese el nombre a buscar: ").strip()
    resultados = agenda.buscar_por_nombre(nombre)

    if not resultados:
        print("❌ No se encontraron contactos.")
        return

    print("\nResultados:")
    for c in resultados:
        print(c)


def opcion_actualizar(agenda):
    try:
        id_c = int(input("ID del contacto a actualizar: "))
    except ValueError:
        print("❌ ID inválido.")
        return

    nuevos = agenda.buscar_por_nombre("")  # obtener todos
    ids_existentes = [c.id for c in nuevos]

    if id_c not in ids_existentes:
        print("❌ No existe un contacto con ese ID.")
        return

    nombre = input("Nuevo nombre: ").strip()
    telefono = input("Nuevo teléfono: ").strip()
    email = input("Nuevo email: ").strip()

    contacto_actualizado = Contacto(nombre, telefono, email, id=id_c)
    agenda.actualizar_contacto(contacto_actualizado)

    print("✔ Contacto actualizado correctamente.")


def opcion_borrar(agenda):
    try:
        id_c = int(input("ID del contacto a borrar: "))
    except ValueError:
        print("❌ ID inválido.")
        return

    agenda.borrar_por_id(id_c)
    print("✔ Contacto borrado.")


def main():
    agenda = Agenda()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            opcion_agregar(agenda)

        elif opcion == "2":
            opcion_listar(agenda)

        elif opcion == "3":
            opcion_buscar(agenda)

        elif opcion == "4":
            opcion_actualizar(agenda)

        elif opcion == "5":
            opcion_borrar(agenda)

        elif opcion == "6":
            print("Saliendo del programa...")
            break

        else:
            print("❌ Opción no válida.")


if __name__ == "__main__":
    main()
