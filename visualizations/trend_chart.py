import pandas as pd
import plotly.express as px

from components.options import INDICATORS
from visualizations.theme import PALETTE, empty_figure, style


def make_trend(countries, world, indicator, selected):
    df = pd.concat([countries[countries['country'].isin(selected or [])], world])
    df = df.dropna(subset=[indicator])
    if df.empty:
        return empty_figure('Select at least one country')
    fig = px.line(df, x='year', y=indicator, color='country', color_discrete_sequence=PALETTE,
                  labels={indicator: INDICATORS[indicator], 'year': 'Year'})
    fig.update_traces(line_width=3)
    fig.for_each_trace(lambda t: t.update(line_dash='dot', line_color='#94A3B8')
                       if t.name == 'World' else None)
    fig.update_layout(hovermode='x unified', legend_title_text='')
    return style(fig, f'{INDICATORS[indicator]} over time')
