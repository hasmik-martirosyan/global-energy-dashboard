# Global Energy Transition Dashboard

![Dashboard](screenshot.png)

An interactive dashboard about how clean the world's electricity is, built with Python, Pandas, Plotly and Dash.
I made it as a homework project in my Master's in Data Science in Business at Yerevan State University.

## Questions
- Is electricity around the world getting cleaner?
- Which countries do best and worst?
- Do richer countries have cleaner electricity?

## Main findings
- The renewables share of world electricity was 18.7% in 2000, 19.7% in 2010 and 31.9% in 2024.
- In 2022, GDP per person was strongly linked to energy use per person (rank correlation 0.94), but almost not at all to carbon intensity (0.05).
- Armenia's renewables share fell from 40.5% in 2010 to 34.1% in 2022, and carbon intensity rose from 147 to 241 gCO2/kWh.

## Features
- World map, top 10 ranking, trends over time, electricity mix, wealth vs carbon intensity, correlation heatmap
- Filters for indicator, year and countries; click a country on the map to see its electricity mix
- Carbon price simulator: extra cost per MWh and yearly bill for the selected countries

## How to run
Python 3.12 or newer is needed.

```
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:8050. For the data exploration, run `python data/eda.py`.

## Project structure
- `app.py` starts the app
- `data/` data files, cleaning (`loader.py`) and exploration (`eda.py`)
- `layouts/`, `components/`, `callbacks/` page layout, controls and interactivity
- `visualizations/` one file per chart
- `assets/` styling

## Data cleaning
- Years 1990 to 2024 only
- Regions such as Europe and OECD removed to avoid double counting; World kept separately
- GDP per person added; missing values are not filled
- GDP data ends in 2022, so the wealth chart is empty for 2023 and 2024

## Limitations
Correlation does not prove cause. The simulator does not include how people and companies would react to a price.

## Data source
[Our World in Data, energy dataset](https://github.com/owid/energy-data), licensed CC BY 4.0.
