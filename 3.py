dias = int(input("¿Cuántos días entrenó esta semana? "))

if dias < 0:
    print("Días inválidos.")
elif dias >= 4:
    print("¡Excelente disciplina!\nGanaste 1 punto de energía.")
elif dias >= 2:
    print("Bien, pero puedes dar más.")
else:
    print("No aflojes, tú puedes mejorar.")
