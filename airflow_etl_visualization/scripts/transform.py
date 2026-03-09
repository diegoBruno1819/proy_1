import pandas as pd


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """Simple transformation: drop NA and add a new column."""
    df = df.dropna()
    df['processed'] = True
    return df


if __name__ == '__main__':
    import sys
    df = pd.read_csv(sys.argv[1])
    result = transform(df)
    print(result.head())
