

def calcular_impuesto(valor, impuesto=19):
    return valor + (valor * impuesto / 100)

total = 0

for i in range(3):
    precio = float(input("Ingrese el precio del producto: "))
    precio_final = calcular_impuesto(precio)
    print("Precio con impuesto:", precio_final)
    total = total + precio_final

print("Total a pagar con impuestos:", total)

# El programa define una función que calcula el precio con impuesto (19% por defecto).
# Luego pide el precio de 3 productos, calcula su precio final con impuesto y los suma
# para mostrar el total a pagar.

