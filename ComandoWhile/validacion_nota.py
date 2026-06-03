# Proyecto: Python Intermedio - Registro de Notas con Validación
print("--- SISTEMA DE REGISTRO DE NOTAS (SENATI) ---")
print("Ingrese las notas de los alumnos (0 para salir y calcular el promedio).\n")

suma_notas = 0
contador_alumnos = 0

while True:
    # Ingreso de datos vía teclado
    nota = float(input(f"Ingrese la nota del alumno {contador_alumnos + 1}: "))
    
    # Condición de salida del bucle
    if nota == 0:
        break
        
    # Validación de rango de notas (0 a 20)
    if nota < 0 or nota > 20:
        print("❌ Error: La nota debe estar entre 0 y 20. Intente nuevamente.")
        continue  # Regresa al inicio del bucle sin contar esta nota
        
    # Acumulación de datos válidos
    suma_notas += nota
    contador_alumnos += 1

# Cálculo y muestra de resultados finales
print("\n--- RESULTADOS FINALES ---")
if contador_alumnos > 0:
    promedio = suma_notas / contador_alumnos
    print(f"Total de alumnos evaluados: {contador_alumnos}")
    print(f"Promedio general del aula: {promedio:.2f}")
else:
    print("No se registraron notas en el sistema.")

--------7889
# Proyecto: Python Intermedio - Generador Automatizado de Tablas
print("--- GENERADOR DE TABLAS DE MULTIPLICAR ---\n")

# Ingreso de datos esenciales vía teclado
numero = int(input("¿De qué número desea generar la tabla?: "))
limite = int(input("¿Hasta qué número desea multiplicar? (Ej. 12, 15, 20): "))

print(f"\n✨ Generando la tabla del {numero} hasta el {limite}:")
print("-" * 30)

# El bucle FOR utiliza el límite ingresado por el usuario (+1 para incluirlo)
for i in range(1, limite + 1):
    resultado = numero * i
    print(f" -> {numero} x {i} = {resultado}")

print("-" * 30)
print("Proceso de iteración finalizado con éxito.")
