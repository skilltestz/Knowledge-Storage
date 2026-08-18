"""Fast access to the Parquet mirrors written by to_parquet.py.

Every report/dashboard script should read data through here instead of opening the
OneDrive .xlsx directly.

    from db import scan, load

    # lazy: only the columns and rows the query touches are read off disk
    revenue = (
        scan("history_purchase")
        .filter(pl.col("Round") == "2026-08")
        .group_by(["Branch Name", "Category"])
        .agg(pl.col("Payment Amount").sum().alias("Revenue"))
        .collect()
    )

    # eager: whole table in memory
    df = load("history_purchase")
"""

from __future__ import annotations

from pathlib import Path

import polars as pl

PARQUET_DIR = Path(__file__).parent / "parquet"


def available() -> list[str]:
    """Names that can be passed to scan()/load()."""
    return sorted(p.stem for p in PARQUET_DIR.glob("*.parquet"))


def _path(name: str) -> Path:
    p = PARQUET_DIR / f"{name}.parquet"
    if not p.exists():
        raise FileNotFoundError(
            f"no parquet for '{name}'. Available: {', '.join(available()) or '(none)'}. "
            f"Build it with: python to_parquet.py {name}"
        )
    return p


def scan(name: str) -> pl.LazyFrame:
    """Lazy handle - filters and column selections are pushed down into the file."""
    return pl.scan_parquet(_path(name))


def load(name: str, columns: list[str] | None = None) -> pl.DataFrame:
    """Read the table into memory, optionally only the given columns."""
    return pl.read_parquet(_path(name), columns=columns)


def schema(name: str) -> dict[str, pl.DataType]:
    """Column names and dtypes without reading any data."""
    return dict(pl.scan_parquet(_path(name)).collect_schema())


if __name__ == "__main__":
    for name in available():
        lf = scan(name)
        cols = lf.collect_schema()
        rows = lf.select(pl.len()).collect().item()
        size = _path(name).stat().st_size / 1024 / 1024
        print(f"{name:22} {rows:>10,} rows x {len(cols):>3} cols  {size:>6.1f} MB")
