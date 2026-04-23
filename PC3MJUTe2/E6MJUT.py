# MJUT

nombre= input("¿Cómo te llamas? ")
genero = input("¿Cuál es tu sexo (Mujer o Hombre)? ")
if genero == "M":
    if nombre.lower() < "m":
        grupo = "A"
    else:
        grupo = "B"
else:
    if nombre.lower() > "n":
        grupo = "A"
    else:
        grupo = "B"
print("Tu grupo es " + grupo)
