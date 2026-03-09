import pandas as pd
import plotly.express as px


def visualize():
    """Read processed data from database and create a plot."""
    # in a simple scenario we read from the CSV for demonstration
    df = pd.read_csv('/opt/airflow/data/output.csv')
    fig = px.bar(df, x=df.columns[0], y=df.columns[1])
    fig.write_html('/opt/airflow/data/visualization.html')


if __name__ == '__main__':
    visualize()
