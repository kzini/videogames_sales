import pandas as pd


def calculate_percentage_sales(part, whole):
    if whole == 0:
        return 0
    return (part / whole) * 100

def get_sales_by_platform_region(df, platform, region):
    if platform not in df['platform'].unique():
        return 0.0

    sales = (
        df[df['platform'] == platform][region]
        .sum()
    )

    return round(sales, 2)

