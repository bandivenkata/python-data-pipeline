"""ReportGenerator: Exports summary stats to CSV and JSON."""

import pandas as pd
import json
import logging
from pathlib import Path
from datetime import datetime

logger = logging.getLogger(__name__)


class ReportGenerator:

    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)

    def generate(self, df: pd.DataFrame, stats: dict) -> str:
        """Generate CSV and JSON reports."""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

        # Save summary JSON
        json_path = self.output_dir / f'summary_{timestamp}.json'
        with open(json_path, 'w') as f:
            json.dump(stats, f, indent=2, default=str)
        logger.info(f"JSON report: {json_path}")

        # Save monthly CSV
        monthly_df = pd.DataFrame(stats['monthly_summary'])
        csv_path = self.output_dir / f'monthly_report_{timestamp}.csv'
        monthly_df.to_csv(csv_path, index=False)
        logger.info(f"CSV report: {csv_path}")

        # Save top customers CSV
        top_df = pd.DataFrame(stats['top_customers'])
        top_csv = self.output_dir / f'top_customers_{timestamp}.csv'
        top_df.to_csv(top_csv, index=False)

        # Save cleaned data
        clean_csv = self.output_dir / f'cleaned_transactions_{timestamp}.csv'
        df.to_csv(clean_csv, index=False)
        logger.info(f"Cleaned data: {clean_csv}")

        return str(json_path)
