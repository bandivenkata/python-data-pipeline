"""
Financial Data Pipeline
-----------------------
Reads raw transaction CSVs, performs data cleaning + analysis using
Pandas & NumPy, generates visualizations with Matplotlib, and exports
summary reports. Mirrors data pipeline work done at Intuit (QuickBooks).
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from pathlib import Path
import logging
import json
from datetime import datetime

from pipeline.extractor import DataExtractor
from pipeline.transformer import DataTransformer
from pipeline.analyzer import DataAnalyzer
from pipeline.visualizer import DataVisualizer
from pipeline.reporter import ReportGenerator

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(name)s | %(message)s'
)
logger = logging.getLogger(__name__)


def run_pipeline(input_path: str, output_dir: str = "output") -> dict:
    """Run the full ETL + analysis pipeline."""
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    logger.info("=" * 60)
    logger.info("Financial Data Pipeline STARTED")
    logger.info(f"Input: {input_path}")
    logger.info("=" * 60)

    # --- EXTRACT ---
    extractor = DataExtractor()
    raw_df = extractor.load_csv(input_path)
    logger.info(f"Extracted {len(raw_df)} raw records")

    # --- TRANSFORM ---
    transformer = DataTransformer()
    clean_df = transformer.clean(raw_df)
    logger.info(f"Cleaned data: {len(clean_df)} records remaining")

    # --- ANALYZE ---
    analyzer = DataAnalyzer()
    stats = analyzer.compute_stats(clean_df)
    logger.info(f"Analysis complete: {json.dumps(stats, indent=2, default=str)}")

    # --- VISUALIZE ---
    visualizer = DataVisualizer(output_dir=output_dir)
    visualizer.plot_monthly_trends(clean_df)
    visualizer.plot_category_breakdown(clean_df)
    visualizer.plot_top_customers(clean_df)
    logger.info("Visualizations saved")

    # --- REPORT ---
    reporter = ReportGenerator(output_dir=output_dir)
    report_path = reporter.generate(clean_df, stats)
    logger.info(f"Report saved to: {report_path}")

    logger.info("Pipeline COMPLETED successfully")
    return stats


if __name__ == "__main__":
    results = run_pipeline(
        input_path="data/sample_transactions.csv",
        output_dir="output"
    )
    print("\n✅ Pipeline Summary:")
    print(json.dumps(results, indent=2, default=str))
