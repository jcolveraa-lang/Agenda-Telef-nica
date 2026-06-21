class Contacto:
    def __init__(self, nombre, telefono, correo):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo

    def mostrar_datos(self):
        return f"Nombre: {self.nombre}, Teléfono: {self.telefono}, Correo: {self.correo}"


class Agenda:
    def __init__(self):
        self.contactos = []

    def agregar_contacto(self, contacto):
        self.contactos.append(contacto)

    def listar_contactos(self):
        if len(self.contactos) == 0:
            print("No existen contactos registrados.")
        else:
            for contacto in self.contactos:
                print(contacto.mostrar_datos())

    def buscar_contacto(self, nombre):
        encontrado = False

        for contacto in self.contactos:
            if contacto.nombre.lower() == nombre.lower():
                print(contacto.mostrar_datos())
                encontrado = True

        if not encontrado:
            print("Contacto no encontrado.")


agenda = Agenda()

while True:
    print("\n===== AGENDA TELEFÓNICA =====")
    print("1. Agregar contacto")
    print("2. Listar contactos")
    print("3. Buscar contacto")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        telefono = input("Teléfono: ")
        correo = input("Correo: ")

        contacto = Contacto(nombre, telefono, correo)
        agenda.agregar_contacto(contacto)

        print("Contacto agregado correctamente.")

    elif opcion == "2":
        agenda.listar_contactos()

    elif opcion == "3":
        nombre = input("Ingrese el nombre a buscar: ")
        agenda.buscar_contacto(nombre)

    elif opcion == "4":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida.")