
cantidad = int(input("¿Cuántos productos compró?: "))


total = 0
for i in range(cantidad):
    precio = float(input(f"Ingrese el precio del producto {i+1}: "))
    total = total + precio


print("El total de la compra es:", total)