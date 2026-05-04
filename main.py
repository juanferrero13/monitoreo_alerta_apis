import logging
from typing import Dict, Any
from logger import setup_global_logging
from file_handler import save_to_json
from services.data_fetcher import fetch_all_data
from services.user_builder import build_user_list
from services.metrics import calculate_metrics


def run() -> Dict[str, Any] | None:
    try:
        users, posts = fetch_all_data()

        if not isinstance(users, list) or not isinstance(posts, list):
            logging.error("Datos inválidos: users o posts no son listas")
            return None

        user_list = build_user_list(users, posts)
        metrics = calculate_metrics(user_list)

        logging.info("Metrics: %s", metrics)

        return {"users": user_list, "metrics": metrics}

    # Errores esperables de datos
    except ValueError as e:
        logging.error("Error de datos: %s", e)
        return None

    except KeyError as e:
        logging.error("Falta clave esperada en datos: %s", e)
        return None

    except TypeError as e:
        logging.error("Tipo de dato inválido: %s", e)
        return None

    # fallback controlado (último recurso)
    except Exception as e:
        logging.exception("Error inesperado en run(): %s", e)
        return None


if __name__ == "__main__":
    setup_global_logging()  # Llamo a tu función global logging
    result = run()
    if result is None:
        logging.error("Pipeline de usuarios/posts falló")
    else:
        logging.info(
            "Pipeline completado: users=%s | avg_posts=%.2f",
            result["metrics"]["total_users"],
            result["metrics"]["average_posts"],
        )
        save_to_json(result)
