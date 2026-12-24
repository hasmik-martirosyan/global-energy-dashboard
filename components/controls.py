from dash import dcc, html

from components.options import INDICATORS


def labeled(title, component, extra_class=''):
    return html.Div([html.Label(title), component], className=f'control {extra_class}')


def build_controls(country_names):
    return html.Div(className='card controls', children=[
        labeled('Indicator', dcc.Dropdown(
            id='indicator', clearable=False, value='renewables_electricity_share_pct',
            options=[{'label': v, 'value': k} for k, v in INDICATORS.items()])),
        labeled('Compare countries', dcc.Dropdown(
            id='countries', multi=True, value=['Armenia', 'Germany', 'China', 'United States'],
            options=country_names), 'wide'),
        labeled('Electricity mix of', dcc.Dropdown(
            id='mix-country', clearable=False, value='Armenia', options=country_names)),
        labeled('Year', dcc.Slider(
            id='year', min=1990, max=2024, step=1, value=2022,
            marks={y: str(y) for y in range(1990, 2025, 5)},
            tooltip={'placement': 'bottom', 'always_visible': True}), 'full'),
    ])


def build_price_control():
    return dcc.Slider(id='carbon-price', min=0, max=200, step=10, value=50,
                      marks={p: f'${p}' for p in range(0, 201, 50)},
                      tooltip={'placement': 'bottom', 'always_visible': True})
