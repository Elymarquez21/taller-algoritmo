
inicial = int(input("Ingrese la cantidad inicial del producto: "))
vendida = int(input("Ingrese la cantidad vendida: "))
recibida = int(input("Ingrese la cantidad recibida: "))


inventario_final = inicial - vendida + recibida


print("El inventario final es:", inventario_final, "unidades")