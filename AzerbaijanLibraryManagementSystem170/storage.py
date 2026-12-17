"""CSV storage utilities for the Azerbaijan Library Management System."""


import csv
from pathlib import Path


class Storage:
    """Read and write library records using CSV files."""

    def read_records(self, file_path):
        """Read CSV records and return them as dictionaries."""
        path = Path(file_path)
        if not path.exists():
            return []
        try:
            with path.open("r", newline="", encoding="utf-8") as file:
                return list(csv.DictReader(file))
        except (OSError, csv.Error) as error:
            raise RuntimeError(f"Could not read {path}: {error}") from error

    def write_records(self, file_path, fieldnames, records):
        """Write dictionaries to a CSV file."""
        path = Path(file_path)
        try:
            with path.open("w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(records)
        except (OSError, csv.Error) as error:
            raise RuntimeError(f"Could not write {path}: {error}") from error

    def file_exists(self, file_path):
        """Check whether a storage file exists."""
        return Path(file_path).exists()

    def ensure_file(self, file_path, fieldnames):
        """Create a CSV file with a header if it does not exist."""
        path = Path(file_path)
        if not path.exists():
            self.write_records(path, fieldnames, [])
