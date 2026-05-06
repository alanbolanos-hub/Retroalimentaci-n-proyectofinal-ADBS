# Alan Bolaños
def calcular(h, t):
    total = h * t
    return total

h = float(input("Ingrese cantidad de horas trabajadas: "))

t = float(input("Ingrese tarifa por hora: "))

pago = calcular(h, t)

print("🤷‍♂️ El pago total es: Q", pago)

