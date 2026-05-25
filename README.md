# 🏦 Banco Digital Nova

Sistema bancario de consola desarrollado en Python. Simula las operaciones básicas de un banco real con una experiencia humanizada y fluida.

## ✨ Funcionalidades

- Crear cuenta con nombre, documento y PIN cifrado
- Iniciar sesión con autenticación segura (SHA-256)
- Depositar dinero
- Retirar dinero (con validación de saldo)
- Transferir a otras cuentas por número de cuenta
- Ver historial de los últimos 10 movimientos
- Datos persistentes en archivo `cuentas.json`

## 🚀 Cómo ejecutar

```bash
python banco.py
```

> Requiere Python 3.6 o superior. No necesita instalar librerías externas.

## 📁 Estructura

```
banco-python/
├── banco.py        # Programa principal
├── cuentas.json    # Se genera automáticamente al crear cuentas
└── README.md
```

## 🔒 Seguridad

Los PINs se almacenan cifrados con SHA-256, nunca en texto plano.
