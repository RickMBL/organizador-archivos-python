from pathlib import Path
import shutil

carpeta = Path.home() / "OneDrive" / "Escritorio" / "prueba_descargas"

categorias = {
    ".pdf": "Documentos",
    ".jpg": "Imagenes",
    ".png": "Imagenes",
    ".txt": "Texto",
    ".xlsx": "Hojas_calculo",
}


def obtener_ruta_sin_colision(destino_dir: Path, nombre_archivo: str) -> Path:
    candidata = destino_dir / nombre_archivo
    if not candidata.exists():
        return candidata

    base = Path(nombre_archivo).stem
    ext = Path(nombre_archivo).suffix
    contador = 1
    while True:
        nueva = destino_dir / f"{base}_{contador}{ext}"
        if not nueva.exists():
            return nueva
        contador += 1


if not carpeta.exists():
    print(f"No encuentro la carpeta: {carpeta}")
else:
    movidos = 0
    for archivo in carpeta.iterdir():
        if archivo.is_file() and archivo.suffix:
            ext = archivo.suffix.lower()
            categoria = categorias.get(ext, "Otros")

            destino_dir = carpeta / categoria
            destino_dir.mkdir(parents=True, exist_ok=True)

            ruta_final = obtener_ruta_sin_colision(destino_dir, archivo.name)
            shutil.move(str(archivo), str(ruta_final))
            movidos += 1
            print(f"Movido: {archivo.name} -> {categoria}/{ruta_final.name}")

    print(f"Listo. Archivos movidos: {movidos}")