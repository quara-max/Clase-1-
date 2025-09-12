diccionario = {}

casa = input("Escribe si tu casa (grande o chica): ")
personas = input("Cuantas personas viven dentro de la casa?: ")

diccionario = {
    "casa" : casa,
    'personas' : personas
}

llave = input("A que informacion queres acceder (casa, personas): ")

try:
    pedido = diccionario[llave]
    print("Ejecutado sin molestias\n")
except KeyError as e:
    print("\nNo existe esa llave. Error: ", {e})
else:
    print(pedido)
finally:
    print("\nMe ejecuto siempre")