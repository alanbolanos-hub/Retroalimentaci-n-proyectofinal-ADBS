# Alan Bolaños
def generar(nombre, apellido, dominio):
    correo = nombre.lower() + "." + apellido.lower() + "@" + dominio.lower()
    return correo

nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido")
dominio = input("Ingrese el domino de la empresa(ej: empresa.com)")

correo = generar(nombre, apellido, dominio)

print("😊Su correo institucional es: ", correo)



