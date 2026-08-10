cantidad = int(input("Ingrese la cantidad de productos: "))
precio_unitario = 2000

if cantidad < 0:
    print("Cantidad inválida.")
else:
    total = precio_unitario * cantidad
    if cantidad >= 30:
        total *= 0.85
    elif cantidad >= 10:
        total *= 0.95
    if total < 50000:
        total += 5000
    print(f"Total a pagar: ${int(total)}")
