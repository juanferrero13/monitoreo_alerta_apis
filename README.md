# API Monitoring Automation

## Descripción

Pipeline de automatización desarrollado en Python que consume múltiples APIs, procesa los datos obtenidos y genera métricas de actividad por usuario.

El sistema incluye manejo robusto de errores, reintentos automáticos y logging estructurado.

---

## Funcionalidades

* Consumo de APIs externas
* Reintentos automáticos con backoff exponencial
* Manejo de errores y validación de datos
* Procesamiento y transformación de datos
* Generación de métricas (actividad de usuarios)
* Logging en consola y archivo

---

## Tecnologías utilizadas

* Python 3
* requests
* tenacity
* python-dotenv
* logging

---

## Instalación

1. Clonar el repositorio:

```bash
git clone <repo-url>
cd monitoreo_alerta_apis
```

2. Crear y activar entorno virtual:

```bash
python -m venv .venv
.venv\Scripts\activate
```

3. Instalar dependencias:

```bash
pip install -r requirements.txt
```

---

## Configuración

Crear un archivo `.env` en la raíz del proyecto:

```env
USERS_URL=https://jsonplaceholder.typicode.com/users
POSTS_URL=https://jsonplaceholder.typicode.com/posts
TIMEOUT=5
MAX_RETRIES=3
```

---

## Ejecución

```bash
python main.py
```

---

## Ejemplo de salida

```text
Pipeline OK | users=10 | avg_posts=10.00
```

---

## Arquitectura

* `main.py` → orquestador del pipeline
* `api_client.py` → consumo de APIs con retry
* `services/` → lógica de negocio (transformación y métricas)
* `config.py` → configuración centralizada
* `logger.py` → configuración de logging

---

## Estructura del proyecto

```
monitoreo_alerta_apis/
│
├── main.py
├── api_client.py
├── config.py
├── file_handler.py
├── logger.py
├── services/
├── requirements.txt
├── .gitignore
├── .env (no incluido)
└── README.md
```

---

## Notas

* El archivo `.env` no se incluye en el repositorio
* El proyecto está diseñado con separación de responsabilidades y manejo robusto de errores

---

## Autor

Proyecto desarrollado como práctica de automatización y consumo de APIs en Python.
