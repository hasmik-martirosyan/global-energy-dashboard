"""Loading and cleaning of the OWID energy data."""
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd

DATA_FILE = Path(__file__).parent / 'owid_energy.csv'
FIRST_YEAR, LAST_YEAR = 1990, 2024


@lru_cache(maxsize=1)
def load_data():
    """Return (countries, world). Cleaning steps:
    1. keep 1990-2024 (earlier years are almost empty for electricity data)
    2. keep real countries only (rows with an ISO code); aggregates like
       'Europe' or 'OECD' would double count, so 'World' is kept separately
    3. add GDP per capita and clip shares to the 0-100 range
    """
    raw = pd.read_csv(DATA_FILE)
    raw = raw[raw['year'].between(FIRST_YEAR, LAST_YEAR)].copy()
    raw['gdp_per_capita'] = (raw['gdp'] / raw['population']).replace([np.inf, -np.inf], np.nan)
    share_cols = [c for c in raw.columns if c.endswith('_share_pct') and 'import' not in c
                  and 'change' not in c and 'total_energy' not in c]
    raw[share_cols] = raw[share_cols].clip(0, 100)
    countries = raw[raw['iso_code'].notna()].reset_index(drop=True)
    world = raw[raw['country'] == 'World'].reset_index(drop=True)
    return countries, world
