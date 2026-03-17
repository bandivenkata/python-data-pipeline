"""DataAnalyzer: Computes statistical insights using Pandas & NumPy."""

import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)


class DataAnalyzer:

    def compute_stats(self, df: pd.DataFrame) -> dict:
        """Compute full statistical summary of transaction data."""
        logger.info("Computing statistics...")

        stats = {
            "overview":         self._overview(df),
            "by_type":          self._by_type(df),
            "by_category":      self._by_category(df),
            "monthly_summary":  self._monthly_summary(df),
            "top_customers":    self._top_customers(df),
            "amount_stats":     self._amount_stats(df),
        }
        return stats

    def _overview(self, df: pd.DataFrame) -> dict:
        return {
            "total_records":       int(len(df)),
            "unique_customers":    int(df['customer_id'].nunique()),
            "date_range_start":    str(df['transaction_date'].min().date()),
            "date_range_end":      str(df['transaction_date'].max().date()),
            "total_volume_usd":    round(float(df['amount'].sum()), 2),
            "avg_transaction":     round(float(df['amount'].mean()), 2),
        }

    def _by_type(self, df: pd.DataFrame) -> dict:
        result = {}
        for tx_type, group in df.groupby('type'):
            result[tx_type] = {
                "count":      int(len(group)),
                "total":      round(float(group['amount'].sum()), 2),
                "avg":        round(float(group['amount'].mean()), 2),
                "pct_of_total": round(len(group) / len(df) * 100, 1),
            }
        return result

    def _by_category(self, df: pd.DataFrame) -> dict:
        grouped = (df.groupby('category')['amount']
                   .agg(['sum', 'mean', 'count'])
                   .sort_values('sum', ascending=False)
                   .head(10))
        return {cat: {"total": round(float(row['sum']), 2),
                      "avg": round(float(row['mean']), 2),
                      "count": int(row['count'])}
                for cat, row in grouped.iterrows()}

    def _monthly_summary(self, df: pd.DataFrame) -> list:
        monthly = (df.groupby(['year', 'month', 'month_name'])['amount']
                   .agg(['sum', 'mean', 'count'])
                   .reset_index()
                   .sort_values(['year', 'month']))
        return [
            {
                "period":    f"{int(r['year'])}-{int(r['month']):02d}",
                "label":     r['month_name'],
                "total":     round(float(r['sum']), 2),
                "avg":       round(float(r['mean']), 2),
                "count":     int(r['count']),
            }
            for _, r in monthly.iterrows()
        ]

    def _top_customers(self, df: pd.DataFrame, n: int = 10) -> list:
        top = (df.groupby('customer_id')['amount']
               .sum()
               .sort_values(ascending=False)
               .head(n)
               .reset_index())
        return [{"customer_id": r['customer_id'],
                 "total_spend": round(float(r['amount']), 2)}
                for _, r in top.iterrows()]

    def _amount_stats(self, df: pd.DataFrame) -> dict:
        amounts = df['amount'].values
        return {
            "min":     round(float(np.min(amounts)), 2),
            "max":     round(float(np.max(amounts)), 2),
            "mean":    round(float(np.mean(amounts)), 2),
            "median":  round(float(np.median(amounts)), 2),
            "std_dev": round(float(np.std(amounts)), 2),
            "p90":     round(float(np.percentile(amounts, 90)), 2),
            "p95":     round(float(np.percentile(amounts, 95)), 2),
            "p99":     round(float(np.percentile(amounts, 99)), 2),
        }
