import pandas as pd

def load_data(path):
    return pd.read_csv(path)


def show_shape(df):
    print("Dataset Shape:", df.shape)