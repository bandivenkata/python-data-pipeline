"""DataExtractor: Loads raw data from CSV/JSON files."""

import pandas as pd
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


class DataExtractor:

    def load_csv(self, path: str) -> pd.DataFrame:
        """Load a CSV file into a Pandas DataFrame."""
        file_path = Path(path)
        if not file_path.exists():
            raise FileNotFoundError(f"Input file not found: {path}")

        df = pd.read_csv(path)
        logger.info(f"Loaded CSV: {path} | Shape: {df.shape} | Columns: {list(df.columns)}")
        return df

    def load_json(self, path: str) -> pd.DataFrame:
        """Load a JSON file into a Pandas DataFrame."""
        df = pd.read_json(path)
        logger.info(f"Loaded JSON: {path} | Shape: {df.shape}")
        return df

    def load_multiple(self, paths: list[str]) -> pd.DataFrame:
        """Load and concatenate multiple CSV files."""
        frames = [self.load_csv(p) for p in paths]
        combined = pd.concat(frames, ignore_index=True)
        logger.info(f"Combined {len(paths)} files → {len(combined)} total records")
        return combined
