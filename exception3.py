a = float(input("Escriba un numero entero: "))
b = int(input("Escriba un numero entero: "))

try:
    resultado = a/b
    print("Ejecutado sin errores\n")
except ZeroDivisionError as e:
    print("Ha ocurrido un error: ", {e})
except ValueError as i:
    print("Ha ocurrido un error: ", {i})
else:
    print(resultado)
finally:
    print("\nMe ejecuto sin problemas")
 

 #----

c = int(input("Escriba un numero entero: "))
d = int(input("Escriba un numero entero: "))

try:
    resultado = c/d
    print("Ejecutado sin errores\n")
except ZeroDivisionError as e:
    print("Ha ocurrido un error: ", {e})
else:
    print(resultado)
finally:
    print("\nMe ejecuto sin problemas")

#----

f = int(input("Escriba un numero entero: "))
h = (input("Escriba una palabra "))

try: 
    resultado = f + h
    print("Ejecutado sin problemas\n")
except TypeError as e:
    print("Hubo un problema: ", {e})
else:
    print(resultado)
finally:
    print("\nMe ejecuto siempre")



#----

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