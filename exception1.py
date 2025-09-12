a = int(input("Escriba un numero entero: "))
b = (input("Escriba una palabra "))

try: 
    resultado = a + b
    print("Ejecutado sin problemas\n")
except TypeError as e:
    print("Hubo un problema: ", {e})
else:
    print(resultado)
finally:
    print("\nMe ejecuto siempre")