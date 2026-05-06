# Alan Bolaños
def calcular(L, M, MI, J, V):
    total = L + M + MI + J + V
    return total

L = float(input("Ingrse las horas trabajadas el lunes: "))
M = float(input("Ingrse las horas trabajadas el martes: "))
MI = float(input("Ingrse las horas trabajadas el miercoles: "))
J = float(input("Ingrse las horas trabajadas el jueves: "))
V = float(input("Ingrse las horas trabajadas el viernes: "))

total = calcular(L, M, MI, J, V)

print("😊Total de horas trabajadas en la semana")

