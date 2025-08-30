Conjunto_A = {1,2,3,4,6, "perro", "gato", "pollo"}
Conjunto_B = {1,2,4,5,7,8, "gato", "tiburon", "perro"}

print(Conjunto_A | Conjunto_B) #Print de ambos conjuntos

print(Conjunto_B & Conjunto_A) #Interseccion

print(Conjunto_A - Conjunto_B)

print(Conjunto_A.issubset(Conjunto_B)) #Subconjunto?

print(f"La cantidad de elementos del Conjunto A es : " + str(len(Conjunto_A)))