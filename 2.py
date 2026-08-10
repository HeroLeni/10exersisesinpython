edad = int(input("Ingrese su edad: "))

if edad < 0:
    print("Error: edad inválida.")
elif edad < 5:
    print("Entrada gratis.")
elif edad <= 11:
    print("Precio: $5.000")
elif edad <= 59:
    print("Precio: $8.000")
else:
    print("Precio: $4.000 (descuento adulto mayor)")
