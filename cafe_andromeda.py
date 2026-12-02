# Programa de registro de ventas para Café Andrómeda

import re
import json
import os

ENCABEZADOS = ("Nº", "Producto", "Cantidad", "Precio Unit.", "Subtotal")

OPCIONES_MENU = (
    "1. Registrar pedido",
    "2. Mostrar pedidos",
    "3. Mostrar total acumulado",
    "4. Guardar pedidos en archivo",
    "5. Cargar pedidos desde archivo",
    "6. Finalizar día y Salir")

archivos_Pedidos = "pedidos.json"


# Validamos el nombre del producto para asegurarnos de que no esté vacío ni contenga símbolos inválidos.
# Son válidos los acentos, ñ, espacios, números y punto.
def validar_nombre(nombre):
    if not nombre or len(nombre.strip()) == 0:
        return False

    patron = r'^[a-zA-ZáéíóúñÑüÜ\s\d\.]+$'
    return re.match(patron, nombre) is not None


# Registro de un nuevo pedido
def registrar_pedido():
    print("---Nuevo pedido---")

    # Solicitamos nombre, no espacios vacios o simbolos extraños
    while True:
        nombre = input("Nombre del producto: ").strip()
        if not validar_nombre(nombre):
            print("Error: El nombre no puede estar vacío ni contener símbolos inválidos (como @, #, $, etc.). Intente nuevamente.")
        else:
            # Convertimos a mayúsculas para generalizar
            nombre = nombre.upper()
            break

    # Solicitamos cantidad y precio, mayores a cero.
    while True:
        entrada = input("Cantidad vendida (mayor a 0): ")
        try:
            cantidad = int(entrada)  # Convertimos a entero
            if cantidad > 0:
                break
            else:
                print("Error: La cantidad debe ser un número entero mayor a cero. Intente nuevamente.")
        except ValueError:
            print("Error: La cantidad debe ser un número entero sin decimales. Intente nuevamente.")

    while True:
        entrada = input("Precio unitario (mayor a 0): ")
        try:
            precio = float(entrada)
            if precio > 0:
                break
            else:
                print("Error: El precio debe ser un número mayor a cero. Intente nuevamente.")
        except ValueError:
            print("Error: El precio debe ser un número mayor a cero. Intente nuevamente.")

    # Calculo del subtotal
    subtotal = cantidad * precio
    print(f"Subtotal de este pedido: ${subtotal:.2f}")
    return {
        "producto": nombre,
        "cantidad": cantidad,
        "precio": precio,
        "subtotal": subtotal
    }


# Calcula el total acumulado sumando los subtotales 
def calcular_total(pedidos):
    if not pedidos:
        return 0.0
    return sum(pedido['subtotal'] for pedido in pedidos) # accedemos por el nombre


# Consultas de pedidos en forma de tabla
def mostrar_pedidos(pedidos):
    if not pedidos:
        print("\n---No se han registrado pedidos aún.---")
        return

    print("\n" + "=" * 70)
    print("---------------------------Lista de pedidos---------------------------")
    print("=" * 70)
    print(f"{ENCABEZADOS[0]:<4} {ENCABEZADOS[1]:<25} {ENCABEZADOS[2]:<10} {ENCABEZADOS[3]:<15} {ENCABEZADOS[4]:<12}")
    print("-" * 70)

    for i, pedido in enumerate(pedidos, start=1):
       # Acceso por claves del diccionario
        print(f"{i:<4} {pedido['producto']:<25} {pedido['cantidad']:<10} ${pedido['precio']:<14.2f} ${pedido['subtotal']:<11.2f}")
    print("=" * 70)


# Mostrar total acumulado de pedidos
def mostrar_total(pedidos):
    total = calcular_total(pedidos)
    if total == 0 and not pedidos:
        print("\n---No se han registrado pedidos aún.---")
    else:
        print(f"\nTotal acumulado de ventas: ${total:.2f}")


# Menu principal del programa
def mostrar_menu():
    print("\n---MENÚ PRINCIPAL:---")
    for opcion in OPCIONES_MENU:
        print(opcion)


# Funcion de control para evitar errores
def confirmar_continuar():
    while True:
        resp = input("¿Desea continuar? (+/-): ").strip().upper()
        if resp == "+":
            return True
        elif resp == "-":
            return False
        else:
            print("Error: Responda (+) para sí o (-) para no.")


def guardar_pedidos(pedidos, archivo=archivos_Pedidos):
    try:
        with open(archivo, 'w', encoding="utf-8") as f:
            json.dump(pedidos, f, indent=4, ensure_ascii=False)
        print(f"\nPedidos guardados exitosamente en '{archivo}'.")
        return True
    except PermissionError:
        print(f"\nError: No se pudo guardar el archivo '{archivo}' debido a permisos insuficientes.")
        return False
    except OSError as e:
        print(f"\nError: No se pudo guardar el archivo '{archivo}'. Detalles: {e}")
        return False

def cargar_pedidos(archivo=archivos_Pedidos):
    if not os.path.exists(archivo):
        print(f"\nArchivo '{archivo}' no encontrado. Comenzando pedidos con lista vacía.")
        return []

    try:
        with open(archivo, 'r', encoding="utf-8") as f:
            contenido = f.read().strip()
            if not contenido:
                print(f"\nArchivo '{archivo}' está vacío. Comenzando pedidos con lista vacía.")
                return []
            pedidos = json.loads(contenido)
            if not isinstance(pedidos, list):
                print(f"\nError: El contenido del archivo '{archivo}' no es una lista válida. Comenzando pedidos con lista vacía.")
                return []
            print(f"\nPedidos cargados exitosamente desde '{archivo}' ({len(pedidos)} registros).")
            return pedidos
    except json.JSONDecodeError:
        print(f"\nError: El archivo '{archivo}' contiene datos JSON inválidos. Comenzando pedidos con lista vacía.")
        return []
    except PermissionError:
        print(f"\nError: No se pudo leer el archivo '{archivo}' debido a permisos insuficientes. Comenzando pedidos con lista vacía.")
        return []
    except OSError as e:
        print(f"\nError: No se pudo leer el archivo '{archivo}'. Detalles: {e}. Comenzando pedidos con lista vacía.")
        return []

# Ciclo principal
def main():
    print("=" * 50)
    print("---REGISTRO DE VENTAS - CAFÉ ANDRÓMEDA---")
    print("=" * 50)

    pedidos = []  # memoria de pedidos


# Bucle del Menu principal
    while True:
        mostrar_menu()
        try:
            opcion = int(input("Seleccione una opción (1-4): "))
        except ValueError:
            print("Error: Por favor, ingrese un número válido.")
            continue

        if opcion == 1: # registro de pedidos
            while True:
                pedido = registrar_pedido()
                pedidos.append(pedido)
                print("Pedido registrado exitosamente :)")
                if not confirmar_continuar():  # se controla si se desea continuar con otro pedido o volver al menú
                    break


        elif opcion == 2: # muestra pedidos
            mostrar_pedidos(pedidos)

        elif opcion == 3: # muestra el total acumulado 
            mostrar_total(pedidos)

        elif opcion == 4:
            if not pedidos:
                print("\nNo se han registrado pedidos. No hay pedidos para guardar.")
            else:
                guardar_pedidos(pedidos)

        elif opcion == 5:  # Opción para cargar pedidos desde archivo
            pedidos = cargar_pedidos()
        
        elif opcion == 6:  # Opción para finalizar el día y salir
            print("\n---Finalizando el día...---")
            if pedidos:
                resp = input("¿Desea guardar los pedidos antes de salir? (+/-): ").strip().upper()
                if resp == "+":
                    guardar_pedidos(pedidos)
                elif resp == "-":
                    print("Los pedidos NO se guardaron.")
                else:
                    print("Opción no válida. Saliendo sin guardar.")
            else:
                print("No hay pedidos para guardar.")

            print("\nGracias por seguir con nosotros:) ¡Hasta luego!")
            break

        else:
            print("Error: Opción no válida. Por favor, seleccione una opción del 1 al 6.")

if __name__ == "__main__":
    main()
