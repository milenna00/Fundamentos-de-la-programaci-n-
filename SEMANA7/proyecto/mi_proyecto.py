# ============================================================
# ¡¡SISTEMA DE CAFETERIA!!
# Estudiante: Milena Martín del Campo Vidal
# Materia: Fundamentos de Programacion 
# Descripcion: Registra pedidos de cafeteria con descuento a
# estudiantes, calcula totales y guarda la informacion en
# archivos de texto y usa tuplas, matrices y manejo
# de excepciones.
# ============================================================

import os
import time

# Lista de productos y sus precios base
productos = ["Cafe", "Sandwich", "Jugo"]
precios = [35.00, 45.00, 25.00]
MAX_POR_PRODUCTO = 50

# Variable para acumular las ventas del dia
total_dia = 0.00

# Matriz del menu principal: [opcion, descripcion]
MENU = [
    ["1", "Registrar pedido y guardar"],
    ["2", "Ver los archivos disponibles"],
    ["3", "Leer el archivo que gustes"],
    ["4", "Crear un archivo nuevo"],
    ["5", "Agregar un registro a un archivo"],
    ["6", "Consultar el total de las ventas del dia"],
    ["7", "Salir"],
]


def pantalla_carga():
    """Muestra un aviso de carga sencillo con puntos en menos de 5 segundos."""
    print("Cargando sistema", end="")
    for _ in range(5):
        time.sleep(0.5)
        print(".", end="")
    print(" listo!\n")


def solicitar_nombre_usuario():
    """Solicita el nombre o nickname del usuario y devuelve el saludo formal."""
    while True:
        nombre_usuario = input("Ingresa tu nombre: ").strip()
        if nombre_usuario != "":
            nombre_limpio = " ".join(nombre_usuario.split()).title()
            saludo = "Bienvenido/a, " + f"{nombre_limpio}, al Sistema de Cafeteria."
            return saludo
        print("El nombre no puede quedar vacio.")


def pedir_fecha_tupla():
    """Pide la fecha dd/mm/aaaa solo para el año 2026 y devuelve Fecha = dia, mes, año."""
    dias_por_mes = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    while True:
        texto_fecha = input("Ingresa la fecha del pedido (dd/mm/2026): ").strip()
        partes = texto_fecha.split("/")

        if len(partes) != 3:
            print("Formato invalido, por favor usa dd/mm/2026 (ejemplo: 26/11/2026).")
            continue

        try:
            dia = int(partes[0])
            mes = int(partes[1])
            anio = int(partes[2])
        except ValueError:
            print("La fecha debe contener solo numeros enteros.")
            continue

        if anio != 2026:
            print("Solo se permite el año 2026.")
            continue

        if mes < 1 or mes > 12:
            print("El mes debe estar entre 1 y 12.")
            continue

        max_dia = dias_por_mes[mes - 1]
        if dia < 1 or dia > max_dia:
            print(f"El dia {dia} no es valido para el mes {mes} en 2026.")
            continue

        Fecha = dia, mes, anio
        return Fecha


def formatear_fecha(Fecha):
    """Convierte la tupla Fecha = dia, mes, anio en texto dd/mm/aaaa."""
    dia, mes, anio = Fecha
    return f"{dia:02d}/{mes:02d}/{anio}"


def inicializar_archivos_base(Fecha):
    """Crea 4 archivos .txt base si no existen y registra la fecha en tupla."""
    fecha_texto = formatear_fecha(Fecha)
    archivos_iniciales = {
        "pedidos.txt": "Registro de pedidos de la cafeteria\n",
        "menu.txt": "Cafe ($35.00), Sandwich ($45.00), Jugo ($25.00)\n",
        "inventario.txt": "Cafe=50, Sandwich=50, Jugo=50\n",
        "clientes.txt": "Registro de clientes de la cafeteria\n",
    }

    for nombre_archivo, contenido_base in archivos_iniciales.items():
        if not os.path.exists(nombre_archivo):
            try:
                with open(nombre_archivo, "w", encoding="utf-8") as f:
                    f.write(f"[{fecha_texto}] {contenido_base}")
            except OSError as error:
                print(f"No se pudo crear '{nombre_archivo}': {error}")


def inactividad():
    """Simula 10 minutos de inactividad y pregunta si desea continuar (si/no)."""
    print("\nNo se detecto opcion. Iniciando simulacion de inactividad...")
    for minuto in range(1, 11):
        print(f"...{minuto} min de inactividad")
        time.sleep(0.15)

    while True:
        resp = input("Deseas continuar en el menu? (si/no): ").strip().lower()
        if resp == "si":
            return True
        if resp == "no":
            return False
        print("Respuesta no valida. Escribe exactamente 'si' o 'no'.")


def listar_archivos_txt():
    """Devuelve una lista ordenada de los archivos .txt en la carpeta actual."""
    try:
        archivos = []
        for nombre in os.listdir("."):
            if nombre.lower().endswith(".txt") and os.path.isfile(nombre):
                archivos.append(nombre)
        archivos.sort()
        return archivos
    except PermissionError:
        print("No hay permisos para leer la carpeta actual.")
        return []
    except OSError as error:
        print(f"Error al listar archivos: {error}")
        return []


def mostrar_archivos_disponibles():
    """Muestra en pantalla los archivos .txt disponibles."""
    archivos = listar_archivos_txt()
    print("\n===== ARCHIVOS .TXT DISPONIBLES =====")
    if len(archivos) == 0:
        print("No se encontraron archivos .txt en esta carpeta.")
    else:
        for indice, nombre in enumerate(archivos, start=1):
            print(f"{indice}. {nombre}")
    return archivos


def limpiar_nombre_archivo(nombre_entrada):
    """Limpia y asegura que el nombre de archivo termine en .txt."""
    limpio = nombre_entrada.strip()
    if limpio == "":
        return ""
    if not limpio.lower().endswith(".txt"):
        limpio = limpio + ".txt"
    return limpio


def leer_archivo():
    """Permite elegir un archivo .txt y muestra su contenido de forma segura."""
    archivos = mostrar_archivos_disponibles()
    if len(archivos) == 0:
        return

    seleccion = input("Escribe el numero o nombre del archivo a leer: ").strip()
    if seleccion == "":
        print("No escribiste ningun archivo.")
        return

    if seleccion.isdigit():
        idx = int(seleccion) - 1
        if 0 <= idx < len(archivos):
            archivo_objetivo = archivos[idx]
        else:
            print("Numero de archivo fuera de rango.")
            return
    else:
        archivo_objetivo = limpiar_nombre_archivo(seleccion)

    try:
        with open(archivo_objetivo, "r", encoding="utf-8") as f:
            contenido = f.read()
        print(f"\n--- Contenido de '{archivo_objetivo}' ---")
        if contenido == "":
            print("(El archivo esta vacio)")
        else:
            print(contenido, end="" if contenido.endswith("\n") else "\n")
        print("------------------------------------------")
    except FileNotFoundError:
        print(f"Error: el archivo '{archivo_objetivo}' no existe.")
    except PermissionError:
        print(f"Error: sin permisos para abrir '{archivo_objetivo}'.")
    except IsADirectoryError:
        print(f"Error: '{archivo_objetivo}' es una carpeta, no un archivo.")
    except UnicodeDecodeError:
        print(f"Error: no se pudo decodificar '{archivo_objetivo}' en UTF-8.")
    except OSError as error:
        print(f"Error de sistema al leer '{archivo_objetivo}': {error}")


def crear_archivo(Fecha):
    """Crea un archivo .txt nuevo e incluye la fecha de la tupla en su encabezado."""
    fecha_texto = formatear_fecha(Fecha)
    nombre_raw = input("Nombre del nuevo archivo .txt: ").strip()
    nombre_archivo = limpiar_nombre_archivo(nombre_raw)

    if nombre_archivo == "":
        print("El nombre del archivo no puede estar vacio.")
        return

    if os.path.exists(nombre_archivo):
        confirmar = input(
            f"'{nombre_archivo}' ya existe. Deseas sobrescribirlo? (si/no): "
        ).strip().lower()
        if confirmar != "si":
            print("Operacion cancelada.")
            return

    nota_inicial = input("Escribe una nota o encabezado inicial: ").strip()
    if nota_inicial == "":
        nota_inicial = "Archivo creado desde Sistema de Cafeteria"

    try:
        with open(nombre_archivo, "w", encoding="utf-8") as f:
            f.write(f"Fecha de operacion: {fecha_texto}\n")
            f.write(f"[{fecha_texto}] {nota_inicial}\n")
        print(f"Archivo '{nombre_archivo}' creado correctamente.")
    except PermissionError:
        print(f"Error: no tienes permiso para crear '{nombre_archivo}'.")
    except IsADirectoryError:
        print(f"Error: '{nombre_archivo}' coincide con el nombre de una carpeta.")
    except OSError as error:
        print(f"No se pudo crear el archivo '{nombre_archivo}': {error}")


def anexar_registro(nombre_archivo, registro, Fecha):
    """Agrega un registro al final de un archivo existente sin borrar su contenido."""
    fecha_texto = formatear_fecha(Fecha)
    try:
        with open(nombre_archivo, "a", encoding="utf-8") as f:
            f.write(f"[{fecha_texto}] {registro}\n")
        return True
    except FileNotFoundError:
        print(f"Error: '{nombre_archivo}' no existe.")
    except PermissionError:
        print(f"Error: sin permisos para escribir en '{nombre_archivo}'.")
    except IsADirectoryError:
        print(f"Error: '{nombre_archivo}' es una carpeta.")
    except OSError as error:
        print(f"Error al escribir en '{nombre_archivo}': {error}")
    return False


def agregar_registro_menu(Fecha):
    """Permite elegir un archivo y agregarle un registro con la fecha en tupla."""
    archivos = mostrar_archivos_disponibles()
    if len(archivos) == 0:
        print("Primero crea un archivo o coloca tus .txt en la carpeta.")
        return

    seleccion = input("Elige el numero o nombre del archivo para agregar: ").strip()
    if seleccion == "":
        print("No seleccionaste ningun archivo.")
        return

    if seleccion.isdigit():
        idx = int(seleccion) - 1
        if 0 <= idx < len(archivos):
            archivo_objetivo = archivos[idx]
        else:
            print("Numero fuera de rango.")
            return
    else:
        archivo_objetivo = limpiar_nombre_archivo(seleccion)
        if not os.path.exists(archivo_objetivo):
            print(f"El archivo '{archivo_objetivo}' no existe.")
            return

    registro = input("Escribe el registro a agregar: ").strip()
    if registro == "":
        print("El registro no puede estar vacio.")
        return

    if anexar_registro(archivo_objetivo, registro, Fecha):
        print(f"Registro agregado a '{archivo_objetivo}'.")


def registrar_pedido(Fecha):
    """Captura un pedido (max. 50 por producto), calcula totales y guarda en pedidos.txt."""
    global total_dia

    nombre = input("Nombre del cliente: ").strip()
    while nombre == "":
        print("El nombre no puede quedar vacio.")
        nombre = input("Nombre del cliente: ").strip()

    respuesta = input("El cliente es estudiante? (S/N): ").strip().lower()
    while respuesta not in ("s", "n"):
        print("Respuesta no valida. Escribe S o N.")
        respuesta = input("El cliente es estudiante? (S/N): ").strip().lower()

    es_estudiante = respuesta == "s"

    cantidades = []
    for producto in productos:
        if producto == "Cafe":
            pregunta = f"Cuantos cafes quieres? (0 a {MAX_POR_PRODUCTO}): "
        else:
            pregunta = f"Cantidad de {producto.lower()} (0 a {MAX_POR_PRODUCTO}): "

        while True:
            try:
                cantidad = int(input(pregunta))
                if cantidad < 0:
                    print("La cantidad no puede ser negativa.")
                elif cantidad > MAX_POR_PRODUCTO:
                    print(f"El tope es de {MAX_POR_PRODUCTO} unidades por producto.")
                else:
                    cantidades.append(cantidad)
                    break
            except ValueError:
                print("Ingresa una cantidad usando numeros enteros.")

    subtotal = 0.00
    for i in range(len(productos)):
        subtotal += cantidades[i] * precios[i]
    subtotal = round(subtotal, 2)

    descuento = 0.00
    if es_estudiante and subtotal >= 150:
        descuento = round(subtotal * 0.10, 2)

    iva = round((subtotal - descuento) * 0.16, 2)
    total = round(subtotal - descuento + iva, 2)
    total_dia = round(total_dia + total, 2)

    print("\n===== RESUMEN DEL PEDIDO =====")
    print(f"Cliente: {nombre.title()}")
    print(f"Fecha: {formatear_fecha(Fecha)}")

    detalle_items = []
    for i in range(len(productos)):
        importe = cantidades[i] * precios[i]
        print(
            f"{productos[i]}: {cantidades[i]} x "
            f"${precios[i]:.2f} = ${importe:.2f}"
        )
        if cantidades[i] > 0:
            detalle_items.append(f"{productos[i]}={cantidades[i]}")

    print("------------------------------")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Descuento: ${descuento:.2f}")
    print(f"IVA (16%): ${iva:.2f}")
    print(f"Total a pagar: ${total:.2f}")

    resumen_items = ", ".join(detalle_items) if detalle_items else "Sin articulos"
    registro = (
        f"Cliente: {nombre.title()} | Estudiante: {'Si' if es_estudiante else 'No'} | "
        f"Items: {resumen_items} | Subtotal: ${subtotal:.2f} | "
        f"Desc: ${descuento:.2f} | IVA: ${iva:.2f} | Total: ${total:.2f}"
    )

    if anexar_registro("pedidos.txt", registro, Fecha):
        print("Pedido guardado en 'pedidos.txt'.")


def dibujar_menu():
    """Recorre la matriz MENU y muestra las opciones en consola."""
    print("\n===== SISTEMA DE CAFETERIA =====")
    for fila in MENU:
        print(f"| {fila[0]} | {fila[1]:<38} |")
    print("================================")


def main():
    """Controla el flujo principal del programa y la pantalla de inicio."""
    while True:
        saludo = solicitar_nombre_usuario()
        print("\n" + saludo)
        pantalla_carga()
        Fecha = pedir_fecha_tupla()
        inicializar_archivos_base(Fecha)

        while True:
            dibujar_menu()
            entrada = input("Selecciona una opcion (o presiona Enter): ").strip()

            if entrada == "":
                continuar = inactividad()
                if continuar:
                    continue
                else:
                    print("\nRegresando a la pantalla de inicio...\n")
                    break

            try:
                opcion = int(entrada)
            except ValueError:
                print("Opcion no valida. Escribe un numero del menu o presiona Enter.")
                continue

            if opcion == 1:
                registrar_pedido(Fecha)
            elif opcion == 2:
                mostrar_archivos_disponibles()
            elif opcion == 3:
                leer_archivo()
            elif opcion == 4:
                crear_archivo(Fecha)
            elif opcion == 5:
                agregar_registro_menu(Fecha)
            elif opcion == 6:
                print(f"\nVentas acumuladas del dia: ${total_dia:.2f}")
            elif opcion == 7:
                print("\nCerrando el sistema.")
                print(f"Ventas finales del dia: ${total_dia:.2f}")
                return
            else:
                print("Opcion no valida. Selecciona un numero del 1 al 7.")


if __name__ == "__main__":
    main()