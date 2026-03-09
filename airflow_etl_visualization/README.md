# Airflow ETL Pipeline with Visualization

Este proyecto demuestra un pipeline de ETL implementado con Apache Airflow usando operadores de Python para ejecutar scripts, y un componente de visualización de resultados.

## Estructura del proyecto

```
airflow_etl_visualization/
├── dags/                 # Definición de DAGs de Airflow
├── scripts/              # Scripts Python para cada paso ETL
├── data/                 # Archivos de datos de ejemplo y resultados
├── docker-compose.yaml   # Configuración para levantar Airflow en contenedor
├── requirements.txt      # Dependencias Python adicionales
└── README.md             # Esta documentación
```

## Tecnologías utilizadas
- Python 3
- Apache Airflow (Docker Compose)
- SQLite o PostgreSQL para almacenamiento
- [Streamlit](https://streamlit.io) o Plotly para visualización

## Comenzando

1. Clona el repositorio y navega al directorio del proyecto.
2. Construye y levanta los contenedores con `docker-compose up -d`.
3. Abre la interfaz de Airflow en `http://localhost:8080`.
4. Ejecuta el DAG `etl_pipeline` manualmente o deja que corra según el schedule.
5. Revisa los resultados en `data/` y utiliza `scripts/visualize.py` o ejecuta la app de Streamlit.

> **Nota:** Ajusta la configuración de `docker-compose.yaml` y las conexiones según tu entorno.
