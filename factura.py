
consumo = float(input("Ingrese el consumo de agua en metros cúbicos (m³): "))
valor_m3 = float(input("Ingrese el valor por metro cúbico: $"))


valor_total = consumo * valor_m3


print("El valor total de la factura es: $", round(valor_total, 2))