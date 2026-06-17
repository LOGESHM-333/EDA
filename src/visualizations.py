import plotly.express as px
import os

def create_pairplot(df, output_path):
    """Create an interactive scatter matrix (pair plot) using Plotly.
    The resulting HTML file is saved to `output_path`.
    """
    fig = px.scatter_matrix(df.select_dtypes(include='number'))
    fig.update_layout(width=800, height=800)
    fig.write_html(output_path)


def create_bar_chart(df, output_path, column='category'):
    """Create a bar chart showing counts per categorical column.
    """
    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found in DataFrame")
    count_series = df[column].value_counts().reset_index()
    count_series.columns = [column, 'count']
    fig = px.bar(count_series, x=column, y='count', title=f"Count of {column}")
    fig.write_html(output_path)
