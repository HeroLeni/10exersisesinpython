precio_libro = 25000
es_estudiante = input("¿Es estudiante? (s/n): ").lower()
total = precio_libro

if es_estudiante == "s":
    total = precio_libro * 0.85
    cup = input("¿Tiene cupón? Ingrese el código: ")
    if cup == "LIBRO10":
        total *= 0.90
else:
    cup = input("¿Tiene cupón? Ingrese el código: ")  

print(f"Total a pagar: ${int(total)}")
