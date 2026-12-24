from dash import html


def kpi_card(title, value):
    return html.Div([html.Div(title, className='kpi-title'),
                     html.Div(value, className='kpi-value')], className='card kpi')
