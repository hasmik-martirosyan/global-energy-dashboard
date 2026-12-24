import plotly.express as px

from components.options import INDICATORS, SCALES
from visualizations.theme import empty_figure, style


def make_map(countries, indicator, year):
    df = countries[countries['year'] == year].dropna(subset=[indicator])
    if df.empty:
        return empty_figure('No data for this year')
    fig = px.choropleth(df, locations='iso_code', color=indicator, hover_name='country',
                        color_continuous_scale=SCALES[indicator],
                        labels={indicator: INDICATORS[indicator]})
    fig.update_geos(showframe=False, showcoastlines=False, showland=True, landcolor='#E6E8F3',
                    showcountries=True, countrycolor='white', bgcolor='rgba(0,0,0,0)',
                    projection_type='natural earth', projection_rotation_lon=0)
    fig.update_layout(height=470, margin=dict(l=0, r=0, t=60, b=0),
                      coloraxis_colorbar=dict(title='', thickness=12, len=0.65))
    return style(fig, f'{INDICATORS[indicator]}, {year}  (click a country)')
