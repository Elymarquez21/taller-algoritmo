
peso = float(input("Ingrese el peso del paquete en kg: "))


if peso <= 5:
    costo_envio = 10000
else:
    costo_envio = 20000


print("El valor del envío es: $", costo_envio)