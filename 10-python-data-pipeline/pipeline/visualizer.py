"""DataVisualizer: Generates charts using Matplotlib."""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

COLORS = ['#6366f1', '#22c55e', '#f59e0b', '#ef4444', '#14b8a6',
          '#a855f7', '#ec4899', '#3b82f6', '#f97316', '#84cc16']


class DataVisualizer:

    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        plt.style.use('seaborn-v0_8-whitegrid')

    def plot_monthly_trends(self, df: pd.DataFrame):
        """Bar chart of monthly transaction volume."""
        monthly = (df.groupby(['year', 'month'])['amount']
                   .sum().reset_index()
                   .sort_values(['year', 'month']))
        monthly['label'] = monthly.apply(
            lambda r: f"{int(r['year'])}-{int(r['month']):02d}", axis=1)

        fig, ax = plt.subplots(figsize=(14, 6))
        bars = ax.bar(monthly['label'], monthly['amount'],
                      color=COLORS[0], edgecolor='white', linewidth=0.5)

        ax.set_title('Monthly Transaction Volume', fontsize=16, fontweight='bold', pad=15)
        ax.set_xlabel('Month', fontsize=12)
        ax.set_ylabel('Total Amount (USD)', fontsize=12)
        ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()

        path = self.output_dir / 'monthly_trends.png'
        plt.savefig(path, dpi=150, bbox_inches='tight')
        plt.close()
        logger.info(f"Saved: {path}")

    def plot_category_breakdown(self, df: pd.DataFrame):
        """Donut chart for spending by category."""
        cat_totals = (df.groupby('category')['amount']
                      .sum().sort_values(ascending=False).head(8))

        fig, ax = plt.subplots(figsize=(10, 8))
        wedges, texts, autotexts = ax.pie(
            cat_totals.values,
            labels=cat_totals.index,
            autopct='%1.1f%%',
            colors=COLORS[:len(cat_totals)],
            startangle=90,
            wedgeprops=dict(width=0.6, edgecolor='white', linewidth=2),
        )
        for autotext in autotexts:
            autotext.set_fontsize(9)
            autotext.set_fontweight('bold')

        ax.set_title('Spending by Category', fontsize=16, fontweight='bold', pad=20)
        plt.tight_layout()

        path = self.output_dir / 'category_breakdown.png'
        plt.savefig(path, dpi=150, bbox_inches='tight')
        plt.close()
        logger.info(f"Saved: {path}")

    def plot_top_customers(self, df: pd.DataFrame, n: int = 10):
        """Horizontal bar chart for top customers by spend."""
        top = (df.groupby('customer_id')['amount']
               .sum().sort_values(ascending=True).tail(n))

        fig, ax = plt.subplots(figsize=(10, 6))
        bars = ax.barh(top.index, top.values,
                       color=COLORS[2], edgecolor='white', linewidth=0.5)

        ax.set_title(f'Top {n} Customers by Total Spend', fontsize=16,
                     fontweight='bold', pad=15)
        ax.set_xlabel('Total Amount (USD)', fontsize=12)
        ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))

        for bar, val in zip(bars, top.values):
            ax.text(bar.get_width() + bar.get_width() * 0.01,
                    bar.get_y() + bar.get_height() / 2,
                    f'${val:,.0f}', va='center', fontsize=9)

        plt.tight_layout()
        path = self.output_dir / 'top_customers.png'
        plt.savefig(path, dpi=150, bbox_inches='tight')
        plt.close()
        logger.info(f"Saved: {path}")

    def plot_amount_distribution(self, df: pd.DataFrame):
        """Histogram of transaction amount distribution."""
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.hist(df['amount'], bins=50, color=COLORS[0],
                edgecolor='white', linewidth=0.5, alpha=0.85)

        mean_val = df['amount'].mean()
        ax.axvline(mean_val, color=COLORS[3], linestyle='--',
                   linewidth=2, label=f'Mean: ${mean_val:,.2f}')
        ax.legend(fontsize=11)
        ax.set_title('Transaction Amount Distribution', fontsize=16,
                     fontweight='bold', pad=15)
        ax.set_xlabel('Amount (USD)', fontsize=12)
        ax.set_ylabel('Frequency', fontsize=12)
        ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
        plt.tight_layout()

        path = self.output_dir / 'amount_distribution.png'
        plt.savefig(path, dpi=150, bbox_inches='tight')
        plt.close()
        logger.info(f"Saved: {path}")
