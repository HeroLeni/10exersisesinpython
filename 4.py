sabor = input("Ingrese el sabor (chocolate/vainilla): ").lower()

if sabor == "chocolate":
    precio = 4000
elif sabor == "vainilla":
    precio = 3500
else:
    print("Sabor no disponible.")
    precio = None

if precio is not None:
    topping = input("¿Desea topping por $1.000? (s/n): ").lower()
    if topping == "s":
        precio += 1000
    print(f"Total a pagar: ${precio}")
