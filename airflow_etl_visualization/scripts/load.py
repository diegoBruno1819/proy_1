import pandas as pd
from sqlalchemy import create_engine


def load(df: pd.DataFrame, table_name: str = 'results'):
    """Load DataFrame into a database table (Postgres)."""
    engine = create_engine(
        'postgresql+psycopg2://airflow:airflow@postgres/airflow'
    )
    df.to_sql(table_name, engine, if_exists='replace', index=False)


if __name__ == '__main__':
    import sys
    df = pd.read_csv(sys.argv[1])
    load(df)
