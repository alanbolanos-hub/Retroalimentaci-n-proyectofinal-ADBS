# Alan Bolaños

def concatenar(p1, p2, p3):
    resultado = p1 + " | " + p2 + " | " + p3
    return resultado

proyecto1 = input("🤷‍♂️Nombre del proyecto 1: ")
proyecto2 = input("🤷‍♂️Nombre del proyecto 2: ")
proyecto3 = input("🤷‍♂️Nombre del proyecto 3: ")

lista = concatenar(proyecto1, proyecto2, proyecto3)

print("🫡Proyectos activos: ", lista)
