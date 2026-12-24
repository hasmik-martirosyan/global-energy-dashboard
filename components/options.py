"""Indicator names shown in the dropdowns."""
INDICATORS = {
    'renewables_electricity_share_pct': 'Renewables share of electricity (%)',
    'fossil_fuels_electricity_share_pct': 'Fossil fuels share of electricity (%)',
    'low_carbon_electricity_share_pct': 'Low-carbon share of electricity (%)',
    'solar_electricity_share_pct': 'Solar share of electricity (%)',
    'wind_electricity_share_pct': 'Wind share of electricity (%)',
    'electricity_carbon_intensity_gco2eq_per_kwh': 'Carbon intensity of electricity (gCO2/kWh)',
    'electricity_generation_per_capita_kwh': 'Electricity generation per person (kWh)',
    'total_energy_per_capita_kwh': 'Total energy use per person (kWh)',
}

MIX_SOURCES = {
    'coal_electricity_twh': 'Coal', 'gas_electricity_twh': 'Gas', 'oil_electricity_twh': 'Oil',
    'nuclear_electricity_twh': 'Nuclear', 'hydro_electricity_twh': 'Hydro',
    'wind_electricity_twh': 'Wind', 'solar_electricity_twh': 'Solar',
    'bioenergy_electricity_twh': 'Bioenergy',
    'other_renewables_excluding_bioenergy_electricity_twh': 'Other renewables',
}

# One colour family for the whole dashboard: indigo (light = low, dark = high)
SEQ = ['#EEF2FF', '#C7D2FE', '#818CF8', '#4F46E5', '#1E1B4B']
GOOD = BAD = NEUTRAL = SEQ

SCALES = {
    'renewables_electricity_share_pct': GOOD,
    'fossil_fuels_electricity_share_pct': BAD,
    'low_carbon_electricity_share_pct': GOOD,
    'solar_electricity_share_pct': GOOD,
    'wind_electricity_share_pct': GOOD,
    'electricity_carbon_intensity_gco2eq_per_kwh': BAD,
    'electricity_generation_per_capita_kwh': NEUTRAL,
    'total_energy_per_capita_kwh': NEUTRAL,
}
