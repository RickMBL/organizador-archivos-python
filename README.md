# Organizador de Archivos en Python

Script en Python que clasifica archivos de una carpeta en subcarpetas según su extensión y evita sobrescribir duplicados renombrándolos (`archivo_1.ext`).

## Características
- Clasificación por extensión (`.pdf`, `.jpg`, `.png`, `.txt`, `.xlsx`, y `Otros`).
- Creación automática de subcarpetas con `pathlib`.
- Movimiento seguro con `shutil` y control de colisiones de nombres.

## Uso
1. Ajusta la variable `carpeta` en `organizador.py` a tu ruta de pruebas (por ejemplo, `prueba_descargas`).
2. Ejecuta desde consola:
   ```bash
   py organizador.py