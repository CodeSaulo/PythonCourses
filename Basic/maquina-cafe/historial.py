
ARCHIVO_PEDIDOS = "pedidos.txt"

def ver_historial():
    print("\n Historial de Pedidos:")
    try:
        with open(ARCHIVO_PEDIDOS, "r", encoding="utf-8") as archivo:
            pedidos = archivo.readlines()
            if pedidos:
                for i, pedido in enumerate (pedidos , start=1):
                    print(f"{i}. {pedido.strip()}")
            else:
                print("Aun no hay pedidos en el historial.")
    except FileNotFoundError:
        print("No se ha encontrado el archivo de pedidos. Aún no se han realizado pedidos.")