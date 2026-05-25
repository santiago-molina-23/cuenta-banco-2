import time
import os
import json
import hashlib
from datetime import datetime

# ─── Colores para consola ───────────────────────────────────────────────────
class Color:
    VERDE   = "\033[92m"
    ROJO    = "\033[91m"
    AZUL    = "\033[94m"
    AMARILLO= "\033[93m"
    CYAN    = "\033[96m"
    BLANCO  = "\033[97m"
    GRIS    = "\033[90m"
    RESET   = "\033[0m"
    NEGRITA = "\033[1m"

# ─── Utilidades ─────────────────────────────────────────────────────────────
ARCHIVO_DATOS = "cuentas.json"

def limpiar():
    os.system("cls" if os.name == "nt" else "clear")

def pausar(segundos=1.2):
    time.sleep(segundos)

def escribir_lento(texto, delay=0.03):
    for char in texto:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def encabezado():
    limpiar()
    print(Color.AZUL + Color.NEGRITA)
    print("╔══════════════════════════════════════════════╗")
    print("║         🏦  BANCO DIGITAL SANTIAGO  🏦           ║")
    print("║     Tu dinero, seguro y siempre disponible   ║")
    print("╚══════════════════════════════════════════════╝")
    print(Color.RESET)

def hashear(texto):
    return hashlib.sha256(texto.encode()).hexdigest()

def cargar_datos():
    if os.path.exists(ARCHIVO_DATOS):
        with open(ARCHIVO_DATOS, "r") as f:
            return json.load(f)
    return {}

def guardar_datos(datos):
    with open(ARCHIVO_DATOS, "w") as f:
        json.dump(datos, f, indent=2, ensure_ascii=False)

def numero_cuenta():
    import random
    return str(random.randint(1000000000, 9999999999))

def fecha_hora():
    return datetime.now().strftime("%d/%m/%Y %H:%M:%S")

# ─── Registro ───────────────────────────────────────────────────────────────
def registrar_usuario(datos):
    encabezado()
    print(Color.CYAN + "  ── Crear nueva cuenta ──" + Color.RESET)
    print()

    nombre = input("  ¿Cuál es tu nombre completo? → ").strip()
    if not nombre:
        print(Color.ROJO + "  El nombre no puede estar vacío." + Color.RESET)
        pausar()
        return

    cedula = input("  Número de cédula o documento → ").strip()
    if cedula in datos:
        print(Color.AMARILLO + "\n  Ya existe una cuenta con ese documento." + Color.RESET)
        pausar()
        return

    pin = input("  Crea tu PIN de 4 dígitos → ").strip()
    if not pin.isdigit() or len(pin) != 4:
        print(Color.ROJO + "  El PIN debe ser exactamente 4 dígitos." + Color.RESET)
        pausar()
        return

    pin2 = input("  Confirma tu PIN → ").strip()
    if pin != pin2:
        print(Color.ROJO + "  Los PINs no coinciden." + Color.RESET)
        pausar()
        return

    cuenta = numero_cuenta()
    datos[cedula] = {
        "nombre": nombre,
        "cedula": cedula,
        "pin": hashear(pin),
        "cuenta": cuenta,
        "saldo": 0.0,
        "historial": []
    }
    guardar_datos(datos)

    print()
    escribir_lento(Color.VERDE + "  Procesando tu solicitud..." + Color.RESET)
    pausar(1.5)
    print()
    print(Color.VERDE + Color.NEGRITA + f"  ✅ ¡Cuenta creada exitosamente, {nombre.split()[0]}!" + Color.RESET)
    print(Color.GRIS + f"  Número de cuenta: {cuenta}" + Color.RESET)
    print(Color.GRIS + f"  Fecha de apertura: {fecha_hora()}" + Color.RESET)
    print()
    input("  Presiona Enter para continuar...")

# ─── Login ───────────────────────────────────────────────────────────────────
def iniciar_sesion(datos):
    encabezado()
    print(Color.CYAN + "  ── Iniciar sesión ──" + Color.RESET)
    print()

    cedula = input("  Documento de identidad → ").strip()
    if cedula not in datos:
        print(Color.ROJO + "\n  No encontramos ninguna cuenta con ese documento." + Color.RESET)
        pausar()
        return None

    pin = input("  PIN → ").strip()
    if datos[cedula]["pin"] != hashear(pin):
        print(Color.ROJO + "\n  PIN incorrecto. Por favor verifica e intenta de nuevo." + Color.RESET)
        pausar()
        return None

    nombre = datos[cedula]["nombre"].split()[0]
    escribir_lento(f"\n  Verificando identidad", delay=0.05)
    pausar(0.8)
    print(Color.VERDE + f"\n  ¡Bienvenido de nuevo, {nombre}! 👋" + Color.RESET)
    pausar(1.2)
    return cedula

# ─── Menú principal del usuario ─────────────────────────────────────────────
def menu_usuario(datos, cedula):
    while True:
        encabezado()
        usuario = datos[cedula]
        nombre = usuario["nombre"].split()[0]
        saldo  = usuario["saldo"]

        print(Color.BLANCO + f"  Hola, {nombre}  |  Cuenta: {usuario['cuenta']}" + Color.RESET)
        print(Color.VERDE + Color.NEGRITA + f"  Saldo disponible: ${saldo:,.2f}" + Color.RESET)
        print()
        print("  ¿Qué deseas hacer hoy?")
        print()
        print("   1. 💰  Depositar dinero")
        print("   2. 💸  Retirar dinero")
        print("   3. 🔄  Transferir a otra cuenta")
        print("   4. 📋  Ver historial de movimientos")
        print("   5. 👤  Mis datos")
        print("   6. 🚪  Cerrar sesión")
        print()

        opcion = input("  Selecciona una opción → ").strip()

        if opcion == "1":
            depositar(datos, cedula)
        elif opcion == "2":
            retirar(datos, cedula)
        elif opcion == "3":
            transferir(datos, cedula)
        elif opcion == "4":
            ver_historial(datos, cedula)
        elif opcion == "5":
            mis_datos(datos, cedula)
        elif opcion == "6":
            print(Color.GRIS + f"\n  Hasta pronto, {nombre}. ¡Que tengas un excelente día! 😊" + Color.RESET)
            pausar(1.5)
            break
        else:
            print(Color.AMARILLO + "\n  Opción no válida, intenta de nuevo." + Color.RESET)
            pausar()

# ─── Operaciones ─────────────────────────────────────────────────────────────
def depositar(datos, cedula):
    encabezado()
    print(Color.CYAN + "  ── Depósito ──" + Color.RESET)
    print()
    print(Color.GRIS + f"  Saldo actual: ${datos[cedula]['saldo']:,.2f}" + Color.RESET)
    print()

    try:
        monto = float(input("  ¿Cuánto deseas depositar? $ ").replace(",", ""))
        if monto <= 0:
            raise ValueError
    except ValueError:
        print(Color.ROJO + "\n  Monto inválido." + Color.RESET)
        pausar()
        return

    escribir_lento("\n  Procesando depósito...", delay=0.04)
    pausar(1.2)

    datos[cedula]["saldo"] += monto
    datos[cedula]["historial"].append({
        "tipo": "Depósito",
        "monto": monto,
        "fecha": fecha_hora(),
        "saldo_tras": datos[cedula]["saldo"]
    })
    guardar_datos(datos)

    print(Color.VERDE + f"\n  ✅ Depósito de ${monto:,.2f} realizado con éxito." + Color.RESET)
    print(Color.GRIS + f"  Nuevo saldo: ${datos[cedula]['saldo']:,.2f}" + Color.RESET)
    print()
    input("  Presiona Enter para continuar...")

def retirar(datos, cedula):
    encabezado()
    print(Color.CYAN + "  ── Retiro ──" + Color.RESET)
    print()
    print(Color.GRIS + f"  Saldo disponible: ${datos[cedula]['saldo']:,.2f}" + Color.RESET)
    print()

    try:
        monto = float(input("  ¿Cuánto deseas retirar? $ ").replace(",", ""))
        if monto <= 0:
            raise ValueError
    except ValueError:
        print(Color.ROJO + "\n  Monto inválido." + Color.RESET)
        pausar()
        return

    if monto > datos[cedula]["saldo"]:
        print(Color.ROJO + "\n  Fondos insuficientes para realizar este retiro." + Color.RESET)
        pausar()
        return

    escribir_lento("\n  Autorizando retiro...", delay=0.04)
    pausar(1.2)

    datos[cedula]["saldo"] -= monto
    datos[cedula]["historial"].append({
        "tipo": "Retiro",
        "monto": -monto,
        "fecha": fecha_hora(),
        "saldo_tras": datos[cedula]["saldo"]
    })
    guardar_datos(datos)

    print(Color.VERDE + f"\n  ✅ Retiro de ${monto:,.2f} autorizado." + Color.RESET)
    print(Color.GRIS + f"  Saldo restante: ${datos[cedula]['saldo']:,.2f}" + Color.RESET)
    print()
    input("  Presiona Enter para continuar...")

def transferir(datos, cedula):
    encabezado()
    print(Color.CYAN + "  ── Transferencia ──" + Color.RESET)
    print()
    print(Color.GRIS + f"  Saldo disponible: ${datos[cedula]['saldo']:,.2f}" + Color.RESET)
    print()

    destino_cuenta = input("  Número de cuenta destino → ").strip()

    # Buscar destinatario por número de cuenta
    destinatario_id = None
    for doc, info in datos.items():
        if info["cuenta"] == destino_cuenta:
            destinatario_id = doc
            break

    if not destinatario_id or destinatario_id == cedula:
        print(Color.ROJO + "\n  Cuenta destino no encontrada o inválida." + Color.RESET)
        pausar()
        return

    try:
        monto = float(input("  ¿Cuánto deseas transferir? $ ").replace(",", ""))
        if monto <= 0:
            raise ValueError
    except ValueError:
        print(Color.ROJO + "\n  Monto inválido." + Color.RESET)
        pausar()
        return

    if monto > datos[cedula]["saldo"]:
        print(Color.ROJO + "\n  Fondos insuficientes." + Color.RESET)
        pausar()
        return

    nombre_dest = datos[destinatario_id]["nombre"]
    print(f"\n  Destinatario: {Color.BLANCO}{nombre_dest}{Color.RESET}")
    print(f"  Monto: {Color.AMARILLO}${monto:,.2f}{Color.RESET}")
    confirmar = input("\n  ¿Confirmas la transferencia? (s/n) → ").strip().lower()

    if confirmar != "s":
        print(Color.GRIS + "\n  Transferencia cancelada." + Color.RESET)
        pausar()
        return

    escribir_lento("\n  Procesando transferencia...", delay=0.04)
    pausar(1.5)

    datos[cedula]["saldo"] -= monto
    datos[destinatario_id]["saldo"] += monto

    datos[cedula]["historial"].append({
        "tipo": f"Transferencia enviada → {nombre_dest}",
        "monto": -monto,
        "fecha": fecha_hora(),
        "saldo_tras": datos[cedula]["saldo"]
    })
    datos[destinatario_id]["historial"].append({
        "tipo": f"Transferencia recibida ← {datos[cedula]['nombre']}",
        "monto": monto,
        "fecha": fecha_hora(),
        "saldo_tras": datos[destinatario_id]["saldo"]
    })
    guardar_datos(datos)

    print(Color.VERDE + f"\n  ✅ Transferencia de ${monto:,.2f} a {nombre_dest} completada." + Color.RESET)
    print()
    input("  Presiona Enter para continuar...")

def ver_historial(datos, cedula):
    encabezado()
    print(Color.CYAN + "  ── Historial de movimientos ──" + Color.RESET)
    print()

    historial = datos[cedula]["historial"]
    if not historial:
        print(Color.GRIS + "  Aún no tienes movimientos registrados." + Color.RESET)
    else:
        ultimos = historial[-10:][::-1]
        for mov in ultimos:
            signo = "+" if mov["monto"] >= 0 else ""
            color = Color.VERDE if mov["monto"] >= 0 else Color.ROJO
            print(f"  {Color.GRIS}{mov['fecha']}{Color.RESET}  {mov['tipo']}")
            print(f"  {color}{signo}${abs(mov['monto']):,.2f}{Color.RESET}  →  Saldo: ${mov['saldo_tras']:,.2f}")
            print(f"  {Color.GRIS}{'─'*44}{Color.RESET}")

    print()
    input("  Presiona Enter para volver...")

def mis_datos(datos, cedula):
    encabezado()
    print(Color.CYAN + "  ── Mis datos ──" + Color.RESET)
    print()
    u = datos[cedula]
    print(f"  Nombre:          {Color.BLANCO}{u['nombre']}{Color.RESET}")
    print(f"  Documento:       {u['cedula']}")
    print(f"  Número de cuenta:{Color.AMARILLO} {u['cuenta']}{Color.RESET}")
    print(f"  Saldo actual:    {Color.VERDE}${u['saldo']:,.2f}{Color.RESET}")
    print()
    input("  Presiona Enter para volver...")

# ─── Menú de inicio ──────────────────────────────────────────────────────────
def main():
    datos = cargar_datos()

    while True:
        encabezado()
        print("  Bienvenido. ¿Qué deseas hacer?\n")
        print("   1. 🔐  Iniciar sesión")
        print("   2. 📝  Crear cuenta nueva")
        print("   3. ❌  Salir")
        print()

        opcion = input("  Selecciona una opción → ").strip()

        if opcion == "1":
            cedula = iniciar_sesion(datos)
            if cedula:
                menu_usuario(datos, cedula)
        elif opcion == "2":
            registrar_usuario(datos)
        elif opcion == "3":
            encabezado()
            escribir_lento("  Gracias por usar Banco Digital Nova. ¡Hasta pronto! 👋", delay=0.03)
            pausar(1)
            limpiar()
            break
        else:
            print(Color.AMARILLO + "\n  Opción no válida." + Color.RESET)
            pausar()

if __name__ == "__main__":
    main()
