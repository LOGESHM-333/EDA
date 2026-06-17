import os
import polars as pl
from visualizations import create_bar_chart

# Paths
DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'sample_data.csv')
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'output')
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load data using Polars
df = pl.read_csv(DATA_PATH)

# Convert to pandas for Plotly visualizations
pd_df = df.to_pandas()

# Simple stats report using Polars describe
stats_html = df.describe().to_pandas().to_html(index=False)
report_path = os.path.join(OUTPUT_DIR, 'eda_report.html')
with open(report_path, 'w', encoding='utf-8') as f:
    f.write('<h1>EDA Report</h1>')
    f.write(stats_html)
print(f'Simple stats report saved to {report_path}')

# Bar chart (categorical column 'category' if present)
if 'category' in df.columns:
    bar_chart_path = os.path.join(OUTPUT_DIR, 'category_bar.html')
    create_bar_chart(pd_df, bar_chart_path)
    print(f'Category bar chart saved to {bar_chart_path}')
else:
    print('No categorical column "category" found for bar chart.')
