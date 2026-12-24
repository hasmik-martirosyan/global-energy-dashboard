from dash import dcc, html

from components.controls import build_controls, build_price_control
from data.loader import load_data


def build_layout():
    countries, _ = load_data()
    names = sorted(countries.loc[countries['electricity_generation_twh'].notna(), 'country'].unique())

    def graph(graph_id, extra=''):
        return html.Div(dcc.Graph(id=graph_id, config={'displaylogo': False}),
                        className=f'card {extra}')

    return html.Div(className='page', children=[
        html.Div(className='hero', children=[
            html.H1('Global Energy Transition Dashboard'),
            html.P('How fast is electricity getting cleaner, and does wealth explain it? '
                   'Data: Our World in Data, 1990 to 2024.'),
        ]),
        build_controls(names),
        html.Div(id='kpis', className='row'),
        html.Div(className='grid', children=[
            graph('map-chart', 'span-2'),
            graph('trend-chart'), graph('mix-chart'),
            graph('scatter-chart'), graph('top-bar-chart'),
            graph('corr-chart', 'span-2'),
        ]),
        html.Div(className='card bonus', children=[
            html.H2('Bonus: carbon price simulator'),
            html.P('What if every tonne of CO2 from electricity had a price? Move the slider and see how much '
                   'more electricity would cost in the countries you selected above. '
                   'Extra cost per MWh = carbon intensity x price. Yearly bill = emissions x price.'),
            build_price_control(),
            dcc.Graph(id='carbon-chart', config={'displaylogo': False}),
        ]),
    ])
