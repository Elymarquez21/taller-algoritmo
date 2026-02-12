
pesos = float(input("Ingrese el valor en pesos colombianos: "))
tasa_dolar = float(input("Ingrese la tasa de cambio (1 dólar = ? pesos): "))


dolares = pesos / tasa_dolar

print("El valor en dólares es: $", round(dolares, 2), "USD")