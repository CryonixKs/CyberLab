# CyberLab

Laboratorio educativo de ciberseguridad para aprender desarrollo web seguro y pruebas autorizadas.

## Alcance

- Aplicación de práctica propia; no se permiten pruebas contra sistemas ajenos.
- Usa únicamente cuentas y datos ficticios.
- Mantén el servidor enlazado a `127.0.0.1` durante los ejercicios.
- No publiques una instancia con vulnerabilidades intencionales en Internet.

## Requisitos

- Python 3.11 o superior
- pip

## Ejecución local

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Abre http://127.0.0.1:5000

## Estructura

```
CyberLab/
├── app.py
├── requirements.txt
├── README.md
└── templates/
    └── index.html
```

## Ruta de aprendizaje

1. Reconocimiento de nuestra propia aplicación.
2. Validación de entradas y manejo seguro de datos.
3. Comprensión de XSS, inyección SQL y control de acceso en ejemplos aislados.
4. Corrección de fallos y repetición de pruebas.

Los ejemplos vulnerables, cuando se incorporen, deberán permanecer aislados y accesibles solo en el entorno local.
