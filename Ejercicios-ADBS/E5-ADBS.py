# Alan Bolaños
def mostrar(t1, t2, t3, t4):
    resumen = "Tareas asignadas:\n- " + t1 + "\n- " + t2 + "\n- " + t3 + "\n- " + t4
    return resumen

t1 = input("Ingrese su tarea: ")
t2 = input("Ingrese su tarea: ")
t3 = input("Ingrese su tarea: ")
t4 = input("Ingrese su tarea: ")

resultado = mostrar(t1, t2, t3, t4)

print("❤️ Resumen de tareas: \n" + resultado)
