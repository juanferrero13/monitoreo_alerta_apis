import json
import logging


def save_to_json(data, filename="analysis.json"):
    if data is None:
        logging.error("No hay datos para guardar")
        return

    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        logging.info("Archivo JSON guardado correctamente: %s", filename)

    except OSError as e:
        logging.error("Error al escribir archivo: %s", e)
