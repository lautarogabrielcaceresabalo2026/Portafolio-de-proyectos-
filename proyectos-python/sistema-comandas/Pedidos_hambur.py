#Casa hamburgueseria, pedidos.
import datetime 
pedido = 0 
while True:
    pedido += 1
    
    print("=== Hamburgueseria - SISTEMA ===")
    fecha_actual = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    print(fecha_actual)
   
    print(f"PEDIDO #{pedido}")
    
    origen = input("Origen: ")
    cliente = input("Cliente: ")
    modalidad = input("Modalidad: ")
    horario = input("Horario: ")
    pago = input("Pago: ")

    es_promo = input("¿Es promo? (si/no): ").strip().lower()

    if es_promo == "si":
        promo = input("Promo: ")
        total = float(input("Total de la promo: $"))    
    else:
         promo = "No aplica"
         total = float(input("Costo del pedido: $"))

    print(f"TOTAL: ${total:.2f}")

    seguir = input("¿Cargar otro pedido? (si/no): ").strip().lower()
    if seguir != "si":
        print("Cerrando sistema...")
        break
    
print(---------------------------------------------------------------)


       


