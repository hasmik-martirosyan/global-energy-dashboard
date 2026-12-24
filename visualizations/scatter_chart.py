import plotly.express as px

from components.options import GOOD
from visualizations.theme import empty_figure, style

CI = 'electricity_carbon_intensity_gco2eq_per_kwh'


def make_scatter(countries, year):
    df = countries[countries['year'] == year].dropna(
        subset=['gdp_per_capita', CI, 'population', 'renewables_electricity_share_pct'])
    if df.empty:
        return empty_figure('GDP data is available only up to 2022')
    fig = px.scatter(df, x='gdp_per_capita', y=CI, size='population', size_max=45, log_x=True,
                     color='renewables_electricity_share_pct', hover_name='country',
                     color_continuous_scale=GOOD,
                     labels={'gdp_per_capita': 'GDP per person (log scale)',
                             CI: 'Carbon intensity (gCO2/kWh)',
                             'renewables_electricity_share_pct': 'Renewables %'})
    fig.update_traces(marker=dict(line=dict(width=1, color='white'), opacity=0.85))
    return style(fig, f'Wealth vs carbon intensity of electricity, {year}')
