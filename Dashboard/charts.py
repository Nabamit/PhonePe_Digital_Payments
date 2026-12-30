"""
Functions that draw the charts of the dashboard.
Author: Nabamit Dutta
"""

import plotly.express as px
import plotly.graph_objects as go

# PhonePe colours
DARK = "#4b2aad"
VIOLET = "#7b5bd6"
LIGHT = "#bfa8f2"
PALE = "#eee8fc"
TEAL = "#2bb596"
AMBER = "#f0a63c"
CORAL = "#ef7f73"
INK = "#241a45"
GREY = "#6d6782"
VIOLET_SCALE = ["#f0ebfd", "#cdbdf6", "#a68af0", "#6f4bd0", "#371a8c"]

TYPE_COLOURS = {"To shops": DARK, "To people": TEAL, "Bills": AMBER}


def clean_style(figure, left=8, right=8, top=6, bottom=6):
    """Give every chart the same simple style."""
    figure.update_layout(
        font={"family": "Poppins, sans-serif", "size": 11, "color": INK},
        margin={"l": left, "r": right, "t": top, "b": bottom},
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False,
        hoverlabel={"bgcolor": INK, "font": {"color": "white", "family": "Poppins, sans-serif"}},
        dragmode=False,
        clickmode="event+select",
    )
    figure.update_xaxes(title=None, fixedrange=True, showgrid=False, zeroline=False)
    figure.update_yaxes(title=None, fixedrange=True, gridcolor="#eeeaf8", zeroline=False)
    return figure


def short_name(name):
    """One name is too long for a chart."""
    if name == "Dadra and Nagar Haveli and Daman and Diu":
        return "Dadra, NH, Daman, Diu"
    return name


def bar_chart(names, numbers, texts, full_names, chosen=None, text_size=11):
    """Draw horizontal bars. The largest bar (or the chosen state) is dark."""
    colours = []
    for position, name in enumerate(full_names):
        if chosen in full_names:
            is_dark = name == chosen
        else:
            is_dark = position == 0
        colours.append(DARK if is_dark else LIGHT)

    figure = go.Figure(go.Bar(
        x=numbers,
        y=names,
        text=texts,
        customdata=full_names,
        orientation="h",
        marker={"color": colours, "cornerradius": 4},
        textposition="outside",
        textfont={"size": text_size},
        cliponaxis=False,
        hovertemplate="%{y}: %{text}<extra></extra>",
        # Keep our own colours after a click
        selected={"marker": {"opacity": 1}},
        unselected={"marker": {"opacity": 1}},
    ))
    clean_style(figure, right=70)
    figure.update_xaxes(visible=False)
    figure.update_yaxes(autorange="reversed", showgrid=False, automargin=True, tickfont={"size": text_size})
    return figure


def column_chart(names, numbers, texts, colours, hover_names=None, bottom=24):
    """Draw vertical bars."""
    figure = go.Figure(go.Bar(
        x=names,
        y=numbers,
        text=texts,
        customdata=hover_names if hover_names is not None else names,
        marker={"color": colours, "cornerradius": 4},
        textposition="outside",
        cliponaxis=False,
        hovertemplate="%{customdata}: %{text}<extra></extra>",
    ))
    clean_style(figure, top=20, bottom=bottom)
    figure.update_yaxes(visible=False)
    figure.update_xaxes(type="category")
    return figure


def area_chart(periods, column, texts, chosen_year):
    """Draw a line with a light area under it. The chosen year has points."""
    figure = go.Figure(go.Scatter(
        x=periods["period"],
        y=periods[column],
        customdata=texts,
        mode="lines",
        line={"color": DARK, "width": 2.5},
        fill="tozeroy",
        fillcolor="rgba(191,168,242,0.45)",
        hovertemplate="%{x}: %{customdata}<extra></extra>",
    ))
    in_year = periods[periods["year"] == chosen_year]
    figure.add_scatter(
        x=in_year["period"], y=in_year[column], mode="markers", hoverinfo="skip",
        marker={"color": DARK, "size": 9, "line": {"color": "white", "width": 2}},
    )
    clean_style(figure, left=36, bottom=24)
    first_quarters = periods.loc[periods["quarter"] == 1, "period"]
    figure.update_xaxes(tickvals=first_quarters, ticktext=first_quarters.str[:4], tickfont={"color": GREY})
    figure.update_yaxes(rangemode="tozero", nticks=5, tickfont={"color": GREY})
    return figure


def donut_chart(names, numbers, colours, middle_text="", show_names=True):
    """Draw a ring. The names can be shown around it."""
    figure = go.Figure(go.Pie(
        labels=names,
        values=numbers,
        hole=0.66,
        sort=False,
        direction="clockwise",
        marker={"colors": colours, "line": {"color": "white", "width": 3}},
        texttemplate="%{label}<br><b>%{percent:.1%}</b>",
        textposition="outside" if show_names else "none",
        textfont={"size": 11, "color": INK},
        hovertemplate="%{label}: %{percent:.1%}<extra></extra>",
    ))
    if show_names:
        clean_style(figure, left=62, right=62, top=30, bottom=26)
    else:
        clean_style(figure, top=10, bottom=10)
    figure.add_annotation(text=middle_text, x=0.5, y=0.5, showarrow=False, font={"size": 13, "color": DARK})
    return figure


def india_map_chart(table, india_map, column, texts, chosen=None, highest=None):
    """Draw the map of India. A darker state has a higher number."""
    border_colours = []
    border_widths = []
    for name in table["state"]:
        border_colours.append(AMBER if name == chosen else "white")
        border_widths.append(2.5 if name == chosen else 0.6)

    lowest = 0 if table[column].min() >= 0 else table[column].min()
    figure = go.Figure(go.Choropleth(
        geojson=india_map,
        featureidkey="properties.state",
        locations=table["state"],
        z=table[column],
        zmin=lowest,
        zmax=highest or table[column].max(),
        customdata=texts,
        colorscale=VIOLET_SCALE,
        marker={"line": {"color": border_colours, "width": border_widths}},
        colorbar={"thickness": 9, "len": 0.6, "x": 0.98, "outlinewidth": 0, "tickfont": {"size": 10, "color": GREY}},
        hovertemplate="%{location}: %{customdata}<extra></extra>",
        selected={"marker": {"opacity": 1}},
        unselected={"marker": {"opacity": 1}},
    ))
    clean_style(figure, left=0, right=0, top=0, bottom=0)
    figure.update_geos(
        visible=False, projection_type="mercator", bgcolor="rgba(0,0,0,0)",
        lonaxis_range=[67.5, 98], lataxis_range=[6.3, 37.4],
    )
    return figure


def district_treemap(table, column, texts):
    """Draw one box for each district. A bigger box has a higher number."""
    figure = px.treemap(
        table, path=[px.Constant("Districts"), "state", "district"], values=column,
        color=column, color_continuous_scale=VIOLET_SCALE,
    )
    figure.update_traces(
        texttemplate="%{label}<br>%{value:,.2f}",
        hovertemplate="%{label}: %{value:,.2f}<extra></extra>",
        marker={"cornerradius": 4},
        tiling={"pad": 2},
    )
    clean_style(figure, left=0, right=0, top=0, bottom=0)
    figure.update_layout(coloraxis_showscale=False, uniformtext={"minsize": 9, "mode": "hide"})
    return figure


def heatmap_chart(table):
    """Draw the share of each quarter in the year."""
    figure = go.Figure(go.Heatmap(
        x=["Q1", "Q2", "Q3", "Q4"],
        y=table.index.astype(str),
        z=table.values,
        colorscale=VIOLET_SCALE,
        showscale=False,
        xgap=3,
        ygap=3,
        texttemplate="%{z:.1f}%",
        hovertemplate="%{y} %{x}: %{z:.1f}% of the year<extra></extra>",
    ))
    clean_style(figure, left=36, bottom=22)
    figure.update_yaxes(autorange="reversed", type="category", showgrid=False)
    return figure
