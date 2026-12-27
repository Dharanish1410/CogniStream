import sys
from datetime import datetime
from airflow.decorators import dag, task

sys.path.append("/opt/airflow")
from extract.mock_data import generate
from transform.clean_load import load


@dag(schedule="@daily", start_date=datetime(2026, 12, 1), catchup=False)
def cognistream():
    @task
    def extract(ds=None):
        generate(ds, "/opt/airflow/data")

    @task
    def transform_load(ds=None):
        load(ds, "/opt/airflow/data")

    extract() >> transform_load()


cognistream()
