
capital_inicial = float(input("Ingrese el capital inicial: "))
tasa = float(input("Ingrese la tasa de interés por período (%): "))
periodos = int(input("Ingrese el número de períodos: "))


tasa_decimal = tasa / 100
monto_final = capital_inicial * (1 + tasa_decimal) ** periodos


print("El monto final es: $", round(monto_final, 2))