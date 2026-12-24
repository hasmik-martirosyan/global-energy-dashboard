from dash import Input, Output, no_update

from components.kpi import kpi_card
from components.options import INDICATORS
from data.loader import load_data
from visualizations.carbon_price_chart import make_carbon_price
from visualizations.correlation_chart import make_correlation
from visualizations.map_chart import make_map
from visualizations.mix_chart import make_mix
from visualizations.scatter_chart import make_scatter
from visualizations.top_bar_chart import make_top_bar
from visualizations.trend_chart import make_trend

countries, world = load_data()
ISO_TO_NAME = dict(zip(countries['iso_code'], countries['country']))


def register_callbacks(app):
    @app.callback(Output('kpis', 'children'), Input('indicator', 'value'), Input('year', 'value'))
    def update_kpis(indicator, year):
        w = world[world['year'] == year]
        d = countries[(countries['year'] == year) & (countries['population'] >= 1_000_000)
                      ].dropna(subset=[indicator])
        world_ren = w['renewables_electricity_share_pct'].iloc[0] if len(w) else float('nan')
        world_ci = w['electricity_carbon_intensity_gco2eq_per_kwh'].iloc[0] if len(w) else float('nan')
        leader = d.loc[d[indicator].idxmax(), 'country'] if len(d) else 'no data'
        return [kpi_card('World renewables share of electricity', f'{world_ren:.1f}%'),
                kpi_card('World carbon intensity', f'{world_ci:.0f} gCO2/kWh'),
                kpi_card('Countries with data', f'{len(d)}'),
                kpi_card(f'Highest: {INDICATORS[indicator].split(" (")[0]}', leader)]

    @app.callback(Output('map-chart', 'figure'), Output('top-bar-chart', 'figure'),
                  Input('indicator', 'value'), Input('year', 'value'))
    def update_map_and_top(indicator, year):
        return make_map(countries, indicator, year), make_top_bar(countries, indicator, year)

    @app.callback(Output('trend-chart', 'figure'),
                  Input('indicator', 'value'), Input('countries', 'value'))
    def update_trend(indicator, selected):
        return make_trend(countries, world, indicator, selected)

    @app.callback(Output('scatter-chart', 'figure'), Output('corr-chart', 'figure'),
                  Input('year', 'value'))
    def update_relationships(year):
        return make_scatter(countries, year), make_correlation(countries, year)

    # clicking a country on the map selects it for the electricity mix chart
    @app.callback(Output('mix-country', 'value'), Input('map-chart', 'clickData'),
                  prevent_initial_call=True)
    def pick_country_from_map(click):
        name = ISO_TO_NAME.get(click['points'][0].get('location')) if click else None
        return name or no_update

    @app.callback(Output('mix-chart', 'figure'), Input('mix-country', 'value'))
    def update_mix(country):
        return make_mix(countries, country)

    @app.callback(Output('carbon-chart', 'figure'), Input('countries', 'value'),
                  Input('year', 'value'), Input('carbon-price', 'value'))
    def update_carbon_price(selected, year, price):
        return make_carbon_price(countries, selected, year, price)
