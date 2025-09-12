a = int(input("Escriba un numero entero: "))
b = int(input("Escriba un numero entero: "))

try:
    resultado = a/b
    print("Ejecutado sin errores\n")
except ZeroDivisionError as e:
    print("Ha ocurrido un error: ", {e})
else:
    print(resultado)
finally:
    print("\nMe ejecuto sin problemas")

