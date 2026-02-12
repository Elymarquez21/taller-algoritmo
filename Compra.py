
compra = float(input("Ingrese el valor de la compra: "))

if compra > 100000:
    descuento = compra * 0.10
    total = compra - descuento
    print("Se aplicó descuento del 10%")
    print("Valor del descuento:", descuento)
else:
    total = compra


print("Total a pagar:", total)