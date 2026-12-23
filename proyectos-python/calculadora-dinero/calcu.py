print("\n---CALCULADORA DE RENDIMIENTO---")

#Pedir datos al usuario 
import time 
monto_inicial = float(input("Monto inical de pesos: "))
tasa = float(input("Ingresa tasa de interes mensual(%): "))
meses = int(input("Ingresa cantidad de meses: "))

#calculos matematicos 
tasa_decimal = tasa / 100 
monto_final = monto_inicial * (1 + tasa_decimal) ** meses
ganancia = monto_final - monto_inicial

#Mostrar resultados 
print("/n--RESULTADOS--")
print("Procesando...")
time.sleep(0.5)
print("monto final en pesos: ", round(monto_final, 2))
print("ganancia neta:", round(ganancia, 2))

#extra conversion de monedas 
print("\n--Convertidor de dinero--")
print("¿Quieres saber el valor de tus pesos en otras monedas?")
print("1. Dolares")
print("2. Euros")
print("3. No. dejar en pesos.")

opcion = input("Elige opcion (1, 2 o 3):")

if opcion == "1":
    dinero = float(input("Ingrese el dinero que quiere convertir: "))
    cotizacion = dinero / 1627.51
    total_dolares = cotizacion 
    print("Valor en USD: ", round(total_dolares, 2))
elif opcion == "2": 
    dinero = float(input("Ingrese el dinero que quiere convertir: "))
    cotizacion = dinero / 1752.90
    total_euros = cotizacion 
    print("Valor en Euros: ", round(total_euros, 2))
elif opcion == "3": 
    print("No hay problema su monto actual es: ", round(monto_final, 2))
else:
    print("Opcion no valida...")



