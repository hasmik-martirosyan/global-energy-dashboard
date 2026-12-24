import plotly.express as px

from visualizations.theme import empty_figure, style

COLUMNS = {
    'gdp_per_capita': 'GDP per person',
    'total_energy_per_capita_kwh': 'Energy per person',
    'electricity_generation_per_capita_kwh': 'Electricity per person',
    'renewables_electricity_share_pct': 'Renewables %',
    'fossil_fuels_electricity_share_pct': 'Fossil %',
    'solar_electricity_share_pct': 'Solar %',
    'wind_electricity_share_pct': 'Wind %',
    'electricity_carbon_intensity_gco2eq_per_kwh': 'Carbon intensity',
}


def make_correlation(countries, year):
    df = countries[countries['year'] == year][list(COLUMNS)].dropna(axis=1, how='all')
    if df.shape[1] < 2:
        return empty_figure('Not enough data for this year')
    corr = df.rename(columns=COLUMNS).corr(method='spearman').round(2)
    fig = px.imshow(corr, text_auto=True, zmin=-1, zmax=1, color_continuous_scale=['#F59E0B', '#FFFFFF', '#4F46E5'],
                    aspect='auto')
    fig.update_layout(coloraxis_showscale=False)
    return style(fig, f'Rank correlation between indicators, {year}')
