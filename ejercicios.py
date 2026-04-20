def calcular_credito(monto_solicitado, tipo_credito, cuotas):
    # Evaluación con operadores lógicos 'and'
    if monto_solicitado < 1000000 and tipo_credito == 'A':
        tasa_interes = 7.0
    elif monto_solicitado < 1000000 and tipo_credito == 'B':
        tasa_interes = 6.5

    elif monto_solicitado >= 1000000 and monto_solicitado < 2000000 and tipo_credito == 'A':
        tasa_interes = 6.0
    elif monto_solicitado >= 1000000 and monto_solicitado < 2000000 and tipo_credito == 'B':
        tasa_interes = 6.5

    elif monto_solicitado >= 2000000 and tipo_credito == 'A':
        tasa_interes = 5.0
    else:
        # Aquí entra si el monto es >= 2.000.000 y el tipo es 'B'
        tasa_interes = 5.5

    valor_final = monto_solicitado + monto_solicitado * (tasa_interes / 100)
    valor_cuota = valor_final / cuotas

    return valor_final, valor_cuota


try:
    # Captura de datos
    monto_solicitado = int(input("Ingrese el monto solicitado en préstamo: $"))
    tipo_credito = input("Ingrese el tipo de crédito (A o B): ").upper()
    cuotas = int(input("Ingrese la cantidad de cuotas: "))

    # Validaciones manuales que lanzan ValueError
    if tipo_credito not in ['A', 'B']:
        raise ValueError("Tipo de crédito inválido (debe ser A o B)")

    if cuotas <= 0:
        raise ValueError("Las cuotas deben ser mayores a 0")

    if monto_solicitado <= 0:
        raise ValueError("El monto debe ser un valor positivo")

    # Llamada a la función
    valor_final, valor_cuota = calcular_credito(monto_solicitado, tipo_credito, cuotas)

    # Salida formateada
    print(f"\n--- Resumen del Crédito ---")
    print(f"Monto total a pagar: ${int(valor_final)}")
    print(f"Valor de cada cuota: ${int(valor_cuota)}")

except ValueError as e:
    # Maneja errores de entrada (letras en vez de números) o validaciones manuales
    print(f"\n[ERROR]: {e}")
except ZeroDivisionError:
    print("\n[ERROR]: La cantidad de cuotas no puede ser cero.")
except Exception as e:
    # Captura cualquier otro error inesperado
    print(f"\n[ERROR INESPERADO]: {e}")