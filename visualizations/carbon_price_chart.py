"""Bonus chart: what would a carbon price add to the cost of electricity?

extra cost per MWh = carbon intensity (gCO2/kWh) * price (USD per tonne) / 1000
yearly bill        = electricity emissions (million tonnes CO2) * price (USD per tonne)
"""
import plotly.express as px

from visualizations.theme import empty_figure, style

CI = 'electricity_carbon_intensity_gco2eq_per_kwh'
EM = 'electricity_emissions_mtco2eq'


def money(million):
    return f'${million / 1000:,.1f}B' if million >= 1000 else f'${million:,.0f}M'


def make_carbon_price(countries, selected, year, price):
    df = countries[(countries['year'] == year) & countries['country'].isin(selected or [])]
    df = df.dropna(subset=[CI, EM]).copy()
    if df.empty:
        return empty_figure('Choose countries with data (see "Compare countries")')
    df['extra_cost'] = df[CI] * price / 1000
    df['bill'] = df[EM] * price
    df['label'] = df.apply(lambda r: f"${r['extra_cost']:.0f} per MWh,  yearly bill {money(r['bill'])}", axis=1)
    df = df.sort_values('extra_cost')
    fig = px.bar(df, x='extra_cost', y='country', orientation='h', text='label',
                 color_discrete_sequence=['#F59E0B'],
                 labels={'extra_cost': 'Extra cost (USD per MWh)', 'country': ''})
    fig.update_traces(textposition='outside', cliponaxis=False)
    fig.update_xaxes(range=[0, max(df['extra_cost'].max() * 1.6, 1)])
    return style(fig, f'Extra cost of electricity with a carbon price of ${price} per tonne, {year}')
