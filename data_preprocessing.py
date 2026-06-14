"""
data_preprocessing.py

Functions for:
1. Loading data
2. Cleaning data
3. Feature engineering
4. Dataset summary
"""

import pandas as pd


def load_data(filepath="D:\\1- Noor\\8-Agentic AI\\1-Python\\4-Student Performance Analysis Dashboard\\data\\student_data.csv"):
    """
    Load dataset from CSV file.
    """
    df = pd.read_csv(filepath)
    return df


def clean_data(df):
    """
    Basic cleaning.
    """

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Remove extra spaces from column names
    df.columns = df.columns.str.strip()

    return df


def create_features(df):
    """
    Create additional useful features.
    """

    # Average grade from G1, G2, G3
    df["Average_Grade"] = (
        df["G1"] + df["G2"] + df["G3"]
    ) / 3

    # Pass / Fail Status
    df["Pass_Status"] = df["G3"].apply(
        lambda x: "Pass" if x >= 10 else "Fail"
    )

    return df


def get_numeric_columns(df):
    """
    Return numeric columns.
    """

    return df.select_dtypes(
        include=["int64", "float64"]
    ).columns.tolist()


def get_categorical_columns(df):
    """
    Return categorical columns.
    """

    return df.select_dtypes(
        include=["object"]
    ).columns.tolist()


def dataset_summary(df):
    """
    Generate dataset summary.
    """

    summary = {
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Missing Values": int(df.isnull().sum().sum()),
        "Duplicate Rows": int(df.duplicated().sum())
    }

    return summary


def preprocess_data(filepath="D:\\1- Noor\\8-Agentic AI\\1-Python\\4-Student Performance Analysis Dashboard\\data\\student_data.csv"):
    """
    Complete preprocessing pipeline.
    """

    df = load_data(filepath)

    df = clean_data(df)

    df = create_features(df)

    return df
