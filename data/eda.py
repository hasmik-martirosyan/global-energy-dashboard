"""Exploratory data analysis. Run from the project folder: python data/eda.py"""
import pandas as pd

from loader import DATA_FILE, load_data

raw = pd.read_csv(DATA_FILE)
countries, world = load_data()
print('Raw shape:', raw.shape, '| years', raw.year.min(), '-', raw.year.max())
print('Entities:', raw.country.nunique(), '| with ISO code (countries):', raw[raw.iso_code.notna()].country.nunique())

key = ['gdp', 'population', 'renewables_electricity_share_pct', 'fossil_fuels_electricity_share_pct',
       'electricity_carbon_intensity_gco2eq_per_kwh', 'total_energy_per_capita_kwh']
print('\nMissing values (%), cleaned data 1990-2024:')
print((countries[key].isna().mean() * 100).round(1).to_string())
print('\nSummary 2022:')
print(countries[countries.year == 2022][key].describe().round(1).T.to_string())

ci = 'electricity_carbon_intensity_gco2eq_per_kwh'
ren = 'renewables_electricity_share_pct'
w = world.set_index('year')
print('\nWorld renewables share of electricity: 2000 %.1f | 2010 %.1f | 2024 %.1f' % tuple(w.loc[[2000, 2010, 2024], ren]))
print('World carbon intensity: 2000 %.0f | 2010 %.0f | 2024 %.0f' % tuple(w.loc[[2000, 2010, 2024], ci]))
print('World solar share: 2010 %.2f | 2024 %.2f' % tuple(w.loc[[2010, 2024], 'solar_electricity_share_pct']))
print('World wind share: 2010 %.2f | 2024 %.2f' % tuple(w.loc[[2010, 2024], 'wind_electricity_share_pct']))

d22 = countries[countries.year == 2022]
print('\nSpearman 2022, GDP pc vs carbon intensity: %.2f' % d22['gdp_per_capita'].corr(d22[ci], method='spearman'))
print('Spearman 2022, GDP pc vs energy pc: %.2f' % d22['gdp_per_capita'].corr(d22['total_energy_per_capita_kwh'], method='spearman'))
print('Spearman 2022, GDP pc vs renewables share: %.2f' % d22['gdp_per_capita'].corr(d22[ren], method='spearman'))
big = d22[d22.population >= 1e6]
print('Top 5 renewables share 2022:', big.nlargest(5, ren)[['country', ren]].round(1).values.tolist())
print('Top 5 carbon intensity 2022:', big.nlargest(5, ci)[['country', ci]].round(0).values.tolist())
a = countries[countries.year.isin([2010, 2022])].pivot(index='country', columns='year', values=ren).dropna()
print('Countries with higher renewables share in 2022 than 2010: %d of %d' % ((a[2022] > a[2010]).sum(), len(a)))
arm = countries[countries.country == 'Armenia'].set_index('year')
print('\nArmenia:', arm.loc[[2010, 2022], [ren, 'nuclear_electricity_share_pct', 'gas_electricity_share_pct',
      'hydro_electricity_share_pct', ci]].round(1).to_dict('index'))
print('Armenia rank by carbon intensity 2022 (low=clean): ', int(d22[ci].rank().loc[d22.country == 'Armenia'].iloc[0]), 'of', d22[ci].notna().sum())
