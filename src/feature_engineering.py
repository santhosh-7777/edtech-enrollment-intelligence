from sklearn.preprocessing import LabelEncoder


def encode_features(df):

    encoders = {}

    for col in df.select_dtypes(
        include=["object", "string"]
    ).columns:

        le = LabelEncoder()

        df[col] = le.fit_transform(
            df[col].astype(str)
        )

        encoders[col] = le

    return df, encoders