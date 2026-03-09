import pandas as pd


def extract():
    """Read a sample CSV file and return a DataFrame."""
    df = pd.read_csv('/opt/airflow/data/input.csv')
    return df


if __name__ == '__main__':
    df = extract()
    print(df.head())
