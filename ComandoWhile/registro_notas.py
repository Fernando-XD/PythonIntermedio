continuar = "S"

while continuar.upper() == "S":
    nota = float(input("Ingrese una nota: "))
    print(f"Nota registrada: {nota}")

    continuar = input("¿Desea registrar otra nota? (S/N): ")

print("Registro finalizado.")