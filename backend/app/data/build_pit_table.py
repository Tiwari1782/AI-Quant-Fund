"""Build the point-in-time fundamentals table from raw EDGAR company facts.

Run from repo root:  python -m backend.app.data.build_pit_table
Research / paper trading only. Not financial advice.
"""
import json
from pathlib import Path

import pandas as pd
import yaml

from backend.app.data.pit_facts import asof, facts_from_json

ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "data" / "raw" / "edgar" / "companyfacts"
OUT = ROOT / "data" / "processed" / "fundamentals_pit.parquet"
KEY = ["revenue", "net_income", "assets", "equity"]


def main():
    cfg = yaml.safe_load(open(ROOT / "configs" / "universe.yaml"))
    tickers = [t for g in cfg["tickers"].values() for t in g]
    parts, missing = [], []
    for t in tickers:
        f = RAW / f"{t}.json"
        if not f.exists():
            missing.append(t)
            continue
        parts.append(facts_from_json(t, json.loads(f.read_text(encoding="utf-8"))))
    facts = pd.concat(parts, ignore_index=True)
    facts.to_parquet(OUT, index=False)
    print(f"Saved {len(facts):,} facts for {facts['ticker'].nunique()} tickers to {OUT}")
    print(f"Filing dates: {facts['filed'].min().date()} -> {facts['filed'].max().date()}")
    if missing:
        print(f"Missing raw files for: {missing}")

    annual = facts[facts["form"].str.startswith("10-K") & (facts["end"] >= "2015-01-01")]
    cov = (annual.groupby(["ticker", "concept"])["end"].nunique().unstack(fill_value=0)
           .reindex(columns=KEY, fill_value=0))
    weak = cov[(cov < 8).any(axis=1)]
    print(f"\nDistinct annual period-ends since 2015 per key concept (expect about 10-12). "
          f"Tickers with a gap (<8): {len(weak)}")
    if len(weak):
        print(weak.to_string())

    print("\nSpot check (latest FY net income known BEFORE 2020-06-30):")
    for t in ["AAPL", "NVDA", "JPM"]:
        r = asof(facts, t, "net_income", "2020-06-30", "FY")
        if r is None:
            print(f"  {t}: nothing found")
        else:
            print(f"  {t}: period ended {r['end'].date()}, filed {r['filed'].date()}, value {r['val']:,.0f}")


if __name__ == "__main__":
    main()
