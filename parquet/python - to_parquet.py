"""Mirror the big OneDrive Excel databases into Parquet for fast loading.

The OneDrive .xlsx files stay the source of truth (OneDrive syncs them every 3h).
This script converts each registered sheet into database/parquet/<name>.parquet and
skips any source whose .xlsx has not changed since the last conversion.

Usage:
    python to_parquet.py                    # convert everything that is stale
    python to_parquet.py history_purchase   # convert one source
    python to_parquet.py --force            # rebuild even if up to date
    python to_parquet.py --list             # show registered sources and status
"""

from __future__ import annotations

import argparse
import sys
import time
from dataclasses import dataclass
from pathlib import Path

import polars as pl

ONEDRIVE = Path(
    r"C:\Users\burger.ty\OneDrive - Aesthetic Answer Co., Ltd. (Head office)\Work\database"
)
OUT_DIR = Path(__file__).parent / "parquet"

# zstd level 9 is ~15% smaller than the default 3 and costs well under a second here.
COMPRESSION_LEVEL = 9


@dataclass(frozen=True)
class Source:
    name: str  # parquet basename, also the key used by db.py
    file: str  # filename inside ONEDRIVE
    sheet: str
	
    @property
    def xlsx(self) -> Path:
        return ONEDRIVE / self.file

    @property
    def parquet(self) -> Path:
        return OUT_DIR / f"{self.name}.parquet"

    def is_stale(self) -> bool:
        if not self.parquet.exists():
            return True
        return self.xlsx.stat().st_mtime > self.parquet.stat().st_mtime


# Add a line here for every Excel database worth mirroring.
SOURCES: list[Source] = [
    Source("history_purchase", "History_Purchase(DP_Detail).xlsx", "rawdata"),
    Source("customer",         "Customer_Datadase.xlsx",           "sheet1"),
]

MB = 1024 * 1024


def convert(src: Source) -> None:
    xlsx_mb = src.xlsx.stat().st_size / MB
    print(f"{src.name}: reading {src.file} ({xlsx_mb:.0f} MB, sheet '{src.sheet}')...")

    t = time.perf_counter()
    df = pl.read_excel(
        src.xlsx,
        sheet_name=src.sheet,
        engine="calamine",
        # Scan every row when inferring dtypes. The default 1000-row sample guesses
        # wrong on columns that only hold values far down the sheet (e.g. Status).
        infer_schema_length=None,
    )
    read_s = time.perf_counter() - t

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    t = time.perf_counter()
    df.write_parquet(src.parquet, compression="zstd", compression_level=COMPRESSION_LEVEL)
    write_s = time.perf_counter() - t

    out_mb = src.parquet.stat().st_size / MB
    print(
        f"{src.name}: {df.height:,} rows x {df.width} cols | "
        f"read {read_s:.1f}s, write {write_s:.1f}s | "
        f"{xlsx_mb:.0f} MB -> {out_mb:.1f} MB ({xlsx_mb / out_mb:.0f}x smaller)"
    )


def show_status() -> None:
    for src in SOURCES:
        if not src.xlsx.exists():
            state = "SOURCE MISSING"
        elif src.is_stale():
            state = "stale" if src.parquet.exists() else "not built"
        else:
            state = "up to date"
        size = f"{src.parquet.stat().st_size / MB:.1f} MB" if src.parquet.exists() else "-"
        print(f"  {src.name:22} {state:15} {size:>10}  {src.file}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("names", nargs="*", help="sources to convert (default: all stale ones)")
    ap.add_argument("--force", action="store_true", help="rebuild even if up to date")
    ap.add_argument("--list", action="store_true", help="show status and exit")
    args = ap.parse_args()

    if args.list:
        show_status()
        return 0

    by_name = {s.name: s for s in SOURCES}
    if args.names:
        unknown = [n for n in args.names if n not in by_name]
        if unknown:
            print(f"unknown source(s): {', '.join(unknown)}", file=sys.stderr)
            print(f"registered: {', '.join(by_name)}", file=sys.stderr)
            return 2
        targets = [by_name[n] for n in args.names]
    else:
        targets = SOURCES

    failed = 0
    for src in targets:
        if not src.xlsx.exists():
            print(f"{src.name}: SKIP - source not found: {src.xlsx}", file=sys.stderr)
            failed += 1
            continue
        if not args.force and not src.is_stale():
            print(f"{src.name}: up to date, skipping (use --force to rebuild)")
            continue
        convert(src)

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
