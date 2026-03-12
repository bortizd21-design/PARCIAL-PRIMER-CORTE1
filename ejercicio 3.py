def analizar_numeros(*args, **kwargs):
    mostrar_pares = kwargs.get("mostrar_pares", False)
    mostrar_impares = kwargs.get("mostrar_impares", False)

    pares = []
    impares = []

    for num in args:
        if num % 2 == 0:
            pares.append(num)
        else:
            impares.append(num)

    if mostrar_pares:
        print(f"Números pares: {', '.join(map(str, pares))} (Total: {len(pares)})")

    if mostrar_impares:
        print(f"Números impares: {', '.join(map(str, impares))} (Total: {len(impares)})")

        # La función recibe varios números y los separa en pares e impares.
# Con argumentos opcionales se puede elegir si mostrar los pares, los impares o ambos.