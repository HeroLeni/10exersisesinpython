horas = int(input("Ingrese cantidad de horas (0 a 5): "))

if horas < 0:
    print("Horas inválidas.")
else:
    tarifa = horas * 2000
    if horas == 5:
        tarifa += 5000
    print(f"Total a pagar: ${tarifa}")
