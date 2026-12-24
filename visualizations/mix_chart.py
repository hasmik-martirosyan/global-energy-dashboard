import plotly.express as px

from components.options import MIX_SOURCES
from visualizations.theme import SOURCE_COLORS, empty_figure, style


def make_mix(countries, country):
    df = countries[countries['country'] == country]
    if df.empty or df[list(MIX_SOURCES)].isna().all().all():
        return empty_figure('No electricity data for this country')
    long = df.melt(id_vars='year', value_vars=list(MIX_SOURCES), var_name='source',
                   value_name='twh').fillna({'twh': 0})
    long['source'] = long['source'].map(MIX_SOURCES)
    fig = px.area(long, x='year', y='twh', color='source', color_discrete_map=SOURCE_COLORS,
                  category_orders={'source': list(SOURCE_COLORS)},
                  labels={'twh': 'Electricity (TWh)', 'year': 'Year'})
    fig.update_traces(line_width=0.6)
    fig.update_layout(legend_title_text='', hovermode='x unified')
    return style(fig, f'Electricity mix: {country}')
