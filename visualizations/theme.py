import plotly.graph_objects as go

# Palette: indigo family + one amber highlight + neutral grey
PALETTE = ['#4F46E5', '#F59E0B', '#A78BFA', '#1E1B4B', '#0EA5E9', '#94A3B8']
# fossil fuels = greys, clean sources = indigo and violet, solar = amber highlight
SOURCE_COLORS = {'Coal': '#1E1B4B', 'Oil': '#475569', 'Gas': '#94A3B8',
                 'Nuclear': '#C4B5FD', 'Hydro': '#4F46E5', 'Wind': '#818CF8',
                 'Solar': '#F59E0B', 'Bioenergy': '#A5B4FC', 'Other renewables': '#DDD6FE'}
FONT = 'Inter, Segoe UI, Arial, sans-serif'


def style(fig, title):
    fig.update_layout(
        title=dict(text=title, x=0.02, font=dict(size=17, color='#1E1B4B')),
        template='plotly_white', font=dict(family=FONT, color='#1E1B4B', size=13),
        margin=dict(l=45, r=25, t=65, b=45),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        hoverlabel=dict(bgcolor='white', font_size=13, bordercolor='#D8DBEC'))
    fig.update_xaxes(gridcolor='#E7E9F4', zeroline=False)
    fig.update_yaxes(gridcolor='#E7E9F4', zeroline=False)
    return fig


def empty_figure(message):
    fig = go.Figure()
    fig.add_annotation(text=message, showarrow=False, font=dict(size=16, color='#64748B'))
    fig.update_xaxes(visible=False)
    fig.update_yaxes(visible=False)
    return style(fig, '')
