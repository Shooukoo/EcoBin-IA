"""Descarga TrashNet y lo deja en web/dataset/ para entrenar.html.

Uso:  python preparar_dataset.py            (descarga unos 43 MB)
      python preparar_dataset.py ruta.zip   (usa un zip ya descargado)
"""
import io
import json
import pathlib
import re
import sys
import urllib.request
import zipfile

URL = "https://huggingface.co/datasets/garythung/trashnet/resolve/main/dataset-resized.zip"
DESTINO = pathlib.Path(__file__).resolve().parent / "web" / "dataset"
# Solo se extraen imágenes de las carpetas esperadas.
PATRON = re.compile(r"dataset-resized/(cardboard|glass|metal|paper|plastic|trash)/([A-Za-z0-9_-]+\.jpg)")


def main():
    if len(sys.argv) > 1:
        contenido = pathlib.Path(sys.argv[1]).read_bytes()
    else:
        print("Descargando TrashNet...")
        with urllib.request.urlopen(URL) as respuesta:
            contenido = respuesta.read()

    lista = {}
    with zipfile.ZipFile(io.BytesIO(contenido)) as archivo:
        for nombre in archivo.namelist():
            coincide = PATRON.fullmatch(nombre)
            if not coincide:
                continue
            clase, imagen = coincide.groups()
            (DESTINO / clase).mkdir(parents=True, exist_ok=True)
            (DESTINO / clase / imagen).write_bytes(archivo.read(nombre))
            lista.setdefault(clase, []).append(imagen)

    if not lista:
        sys.exit("El zip no contiene las carpetas esperadas.")
    (DESTINO / "lista.json").write_text(json.dumps(lista), encoding="utf-8")
    print("Listo:", {clase: len(imagenes) for clase, imagenes in lista.items()})


if __name__ == "__main__":
    main()
