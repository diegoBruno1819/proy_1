from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator


def default_args():
    return {
        'owner': 'airflow',
        'depends_on_past': False,
        'start_date': datetime(2025, 1, 1),
        'retries': 1,
        'retry_delay': timedelta(minutes=5),
    }


with DAG(
    'etl_pipeline',
    default_args=default_args(),
    schedule_interval='@daily',
    catchup=False,
) as dag:

    extract = BashOperator(
        task_id='extract',
        bash_command='python /opt/airflow/scripts/extract.py > /opt/airflow/data/extracted.csv',
    )

    transform = BashOperator(
        task_id='transform',
        bash_command='python /opt/airflow/scripts/transform.py /opt/airflow/data/extracted.csv > /opt/airflow/data/transformed.csv',
    )

    load = BashOperator(
        task_id='load',
        bash_command='python /opt/airflow/scripts/load.py /opt/airflow/data/transformed.csv',
    )

    visualize = BashOperator(
        task_id='visualize',
        bash_command='python /opt/airflow/scripts/visualize.py',
    )

    extract >> transform >> load >> visualize
