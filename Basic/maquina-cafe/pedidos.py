ARCHIVO_PEDIDOS = "pedidos.txt"

def pedir_cafe():
    print("\n Elige el cafe que prefieras: ")
    print("1. Espresso")
    print("2. Latte")
    print("3. Cappuccino")
    print("4. Americano")
    print("5. Mocha")
    
    opcion = input("Selecciona tu Opción: ")
    
    cafes = {
        "1": "Espresso",
        "2": "Latte",
        "3": "Cappuccino",
        "4": "Americano",
        "5": "Mocha"
    }
    
    if opcion in cafes:
        cafe_seleccionado = cafes[opcion]
        print(f"Has pedido un {cafe_seleccionado}. ¡Disfrútalo!")
        
        with open(ARCHIVO_PEDIDOS, "a", encoding="utf-8") as archivo:
            archivo.write(f"{cafe_seleccionado}\n")
    
    else:
        print("Opción no válida. Por favor, selecciona una opción del menú.")