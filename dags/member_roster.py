
from airflow import DAG
from airflow.operators.python import PythonOperator

from datetime import datetime


def extract_member_data():
    print("Extracting member roster data")


def validate_member_data():
    print("Validating member roster data")


def generate_roster_file():
    print("Generating member roster file")


with DAG(
    dag_id="epic_ca_member_roster",
    start_date=datetime(2026, 12, 8),
    schedule="0 6 * * *",
    catchup=False
) as dag:

    extract = PythonOperator(
        task_id="extract_member_data",
        python_callable=extract_member_data
    )

    validate = PythonOperator(
        task_id="validate_member_data",
        python_callable=validate_member_data
    )

    generate = PythonOperator(
        task_id="generate_roster_file",
        python_callable=generate_roster_file
    )

    extract >> validate >> generate
