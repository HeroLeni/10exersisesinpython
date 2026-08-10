precio_pan = 300
cantidad = int(input("Ingrese la cantidad de panes: "))

if cantidad < 0:
    print("Cantidad inválida.")
else:
    total = precio_pan * cantidad
    if cantidad > 50:
        total *= 0.80
    elif cantidad > 20:
        total *= 0.90 
    print(f"Total a pagar: ${int(total)}")
