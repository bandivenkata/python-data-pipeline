"""DataTransformer: Cleans and transforms raw transaction data using Pandas & NumPy."""

import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)


class DataTransformer:

    def clean(self, df: pd.DataFrame) -> pd.DataFrame:
        """Full cleaning pipeline."""
        logger.info(f"Starting transform. Input shape: {df.shape}")
        df = df.copy()

        df = self._drop_duplicates(df)
        df = self._handle_missing_values(df)
        df = self._normalize_types(df)
        df = self._filter_invalid(df)
        df = self._add_derived_columns(df)

        logger.info(f"Transform complete. Output shape: {df.shape}")
        return df

    def _drop_duplicates(self, df: pd.DataFrame) -> pd.DataFrame:
        before = len(df)
        df = df.drop_duplicates(subset=['transaction_id'])
        logger.info(f"Dropped duplicates: {before - len(df)} removed")
        return df

    def _handle_missing_values(self, df: pd.DataFrame) -> pd.DataFrame:
        df['currency'] = df['currency'].fillna('USD')
        df['description'] = df['description'].fillna('N/A')
        df['category'] = df['category'].fillna('UNCATEGORIZED')
        df = df.dropna(subset=['transaction_id', 'amount', 'customer_id'])
        return df

    def _normalize_types(self, df: pd.DataFrame) -> pd.DataFrame:
        df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
        df['transaction_date'] = pd.to_datetime(df['transaction_date'], errors='coerce')
        df['type'] = df['type'].str.upper().str.strip()
        df['status'] = df['status'].str.upper().str.strip()
        df['category'] = df['category'].str.upper().str.strip()
        return df

    def _filter_invalid(self, df: pd.DataFrame) -> pd.DataFrame:
        before = len(df)
        df = df[df['amount'] > 0]
        df = df.dropna(subset=['transaction_date', 'amount'])
        logger.info(f"Filtered invalid rows: {before - len(df)} removed")
        return df

    def _add_derived_columns(self, df: pd.DataFrame) -> pd.DataFrame:
        df['year']  = df['transaction_date'].dt.year
        df['month'] = df['transaction_date'].dt.month
        df['month_name'] = df['transaction_date'].dt.strftime('%b')
        df['day_of_week'] = df['transaction_date'].dt.day_name()
        df['is_large_transaction'] = df['amount'] > df['amount'].quantile(0.90)

        # Bin amounts into buckets using NumPy
        bins = [0, 100, 500, 1000, 5000, np.inf]
        labels = ['Micro (<$100)', 'Small ($100-500)', 'Medium ($500-1K)',
                  'Large ($1K-5K)', 'XLarge (>$5K)']
        df['amount_bucket'] = pd.cut(df['amount'], bins=bins, labels=labels)
        return df
