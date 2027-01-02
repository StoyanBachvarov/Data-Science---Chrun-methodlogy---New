"""Shared data preparation for the customer analysis workbook."""

from pathlib import Path

import pandas as pd


SALES_FILE = Path(__file__).with_name("Sales Data - sales_private_2015_2016.csv")


def prepare_sales(raw=None):
    """Use the loaded CSV when available, or read it for standalone cells."""
    if raw is None:
        raw = pd.read_csv(SALES_FILE)
    sales = raw.set_axis([
        'date', 'invoice', 'customer', 'name', 'item',
        'quantity', 'amount', 'sales_rep', 'group_1', 'group_2'
    ], axis='columns')
    sales['date'] = pd.to_datetime(sales['date'])
    sales['month'] = sales['date'].dt.to_period('M')
    return sales
