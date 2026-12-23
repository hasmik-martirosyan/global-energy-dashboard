from dash import Dash

from callbacks.dashboard_callbacks import register_callbacks
from layouts.main_layout import build_layout

app = Dash(__name__, title='Global Energy Dashboard')
app.layout = build_layout()
register_callbacks(app)

if __name__ == '__main__':
    app.run(debug=True)
