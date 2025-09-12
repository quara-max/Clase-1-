frase = input("Frase: ")
letra = input("Letra repetida: ")

contador = 0
for i in frase:
    if i == letra:
        contador += 1

print("Repeticion: ", contador)
