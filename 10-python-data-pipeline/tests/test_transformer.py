"""Unit tests for DataTransformer using pytest."""

import pytest
import pandas as pd
import numpy as np
from pipeline.transformer import DataTransformer


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        'transaction_id': ['T1', 'T2', 'T3', 'T1', 'T4'],  # T1 is duplicate
        'customer_id':    ['C1', 'C2', 'C3', 'C1', None],   # T4 has no customer
        'type':           ['credit', 'DEBIT', 'Credit', 'credit', 'debit'],
        'amount':         [100.0, 50.0, -20.0, 100.0, 200.0],  # -20 is invalid
        'currency':       ['USD', None, 'USD', 'USD', 'GBP'],
        'status':         ['completed', 'Completed', 'FAILED', 'completed', 'completed'],
        'description':    ['Payroll', None, 'Grocery', 'Payroll', 'Rent'],
        'category':       ['Income', None, 'Food', 'Income', 'Housing'],
        'transaction_date': ['2024-01-15', '2024-01-16', '2024-01-17', '2024-01-15', '2024-01-18'],
    })


class TestDataTransformer:

    def test_removes_duplicates(self, sample_df):
        transformer = DataTransformer()
        result = transformer.clean(sample_df)
        assert result['transaction_id'].duplicated().sum() == 0

    def test_fills_missing_currency(self, sample_df):
        transformer = DataTransformer()
        result = transformer.clean(sample_df)
        assert result['currency'].isna().sum() == 0
        assert 'USD' in result['currency'].values

    def test_normalizes_type_to_uppercase(self, sample_df):
        transformer = DataTransformer()
        result = transformer.clean(sample_df)
        assert all(result['type'] == result['type'].str.upper())

    def test_filters_negative_amounts(self, sample_df):
        transformer = DataTransformer()
        result = transformer.clean(sample_df)
        assert (result['amount'] > 0).all()

    def test_drops_missing_customer_id(self, sample_df):
        transformer = DataTransformer()
        result = transformer.clean(sample_df)
        assert result['customer_id'].isna().sum() == 0

    def test_adds_derived_columns(self, sample_df):
        transformer = DataTransformer()
        result = transformer.clean(sample_df)
        assert 'year' in result.columns
        assert 'month' in result.columns
        assert 'amount_bucket' in result.columns
        assert 'is_large_transaction' in result.columns
