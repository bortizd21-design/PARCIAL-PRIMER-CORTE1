num = int(input("Ingrese un número entero: "))

mayor = 0

for i in range(1, num + 1):
    print("Tabla del", i)
    
    for j in range(1, 11):
        resultado = i * j
        print(i, "x", j, "=", resultado)
    
    print()
    mayor = i

print("tabla más larga", mayor)

# El programa pide un número y muestra las tablas de multiplicar desde 1 hasta ese número.
# Cada tabla va del 1 al 10 y al final se muestra la última tabla generada.