import plotly.express as px

from components.options import INDICATORS, SCALES
from visualizations.theme import empty_figure, style


def make_top_bar(countries, indicator, year, n=10):
    df = countries[(countries['year'] == year) & (countries['population'] >= 1_000_000)]
    df = df.dropna(subset=[indicator]).nlargest(n, indicator).sort_values(indicator)
    if df.empty:
        return empty_figure('No data for this year')
    fig = px.bar(df, x=indicator, y='country', orientation='h', color=indicator,
                 color_continuous_scale=SCALES[indicator],
                 labels={indicator: INDICATORS[indicator], 'country': ''})
    fig.update_traces(texttemplate='%{x:,.1f}', textposition='outside', cliponaxis=False)
    fig.update_coloraxes(showscale=False)
    fig.update_xaxes(range=[0, df[indicator].max() * 1.15])
    return style(fig, f'Top {n} countries, {year} (more than 1 million people)')
