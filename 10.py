edad = int(input("Ingrese su edad: "))
doc = input("¿Tiene documento? (s/n): ").lower()

if edad < 18:
    print("Entrada denegada")
elif edad >= 18 and doc == "s":
    print("¡Bienvenido al club!")
else:
    print("Debe presentar documento")
