import pandas as pd


def preprocess_data(df):

    df = df.copy()

    df.drop(
        ["Prospect ID", "Lead Number"],
        axis=1,
        inplace=True
    )

    for col in df.columns:

        if pd.api.types.is_numeric_dtype(df[col]):

            df[col] = df[col].fillna(
                df[col].median()
            )

        else:

            df[col] = df[col].fillna(
                df[col].mode()[0]
            )

    return df