import pandas as pd
from pathlib import Path


def load_sales_data(csv_path):
    df = pd.read_csv(csv_path)

    df["Sales"] = pd.to_numeric(df["Sales"])

    df["Date"] = pd.to_datetime(df["Date"])

    return df


def get_branches(df):
    branches = sorted(df["Branch"].unique())
    return ["Semua"] + branches


def get_product_lines(df):
    products = sorted(df["Product line"].unique())
    return ["Semua"] + products


def filter_data(df, branch, product_line):
    filtered = df.copy()

    if branch != "Semua":
        filtered = filtered[filtered["Branch"] == branch]

    if product_line != "Semua":
        filtered = filtered[filtered["Product line"] == product_line]

    return filtered


def summarize_by_product(df):
    summary = df.groupby("Product line")["Sales"].sum().reset_index()
    summary.columns = ["kategori", "total"]
    return summary


def summarize_by_payment(df):
    summary = df.groupby("Payment")["Sales"].sum().reset_index()
    summary.columns = ["pembayaran", "total"]
    return summary