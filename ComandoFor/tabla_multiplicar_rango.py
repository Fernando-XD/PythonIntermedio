numero = int(input("Ingrese el número de la tabla: "))
limite = int(input("Ingrese el límite de la tabla: "))

for i in range(1, limite + 1):
    print(f"{numero} x {i} = {numero * i}")