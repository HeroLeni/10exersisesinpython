tecnica = float(input("Ingrese la nota técnica (0.0 a 5.0): "))
logica = float(input("Ingrese la nota lógica (0.0 a 5.0): "))

if not (0.0 <= tecnica <= 5.0) or not (0.0 <= logica <= 5.0):
    print("Nota fuera de rango.")
else:
    nota_final = tecnica * 0.7 + logica * 0.3
    print(f"Nota final: {round(nota_final,2)}")
    if nota_final >= 3:
        print("Aprobado")
    elif nota_final >= 2:
        print("Revisión")
    else:
        print("Reprobado")
