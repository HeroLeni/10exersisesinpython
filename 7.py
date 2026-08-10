menu = 12000
bebida = input("¿Desea bebida? (s/n): ").lower()
total = menu
if bebida == "s":
    total += 3000
total_con_iva = int(total * 1.08)
print(f"Total con IVA: ${total_con_iva}")
