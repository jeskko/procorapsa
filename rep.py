#!/usr/bin/env python3

import pandas as pd
from weasyprint import HTML
import argparse

parser = argparse.ArgumentParser(description='Generate PDF report from Procountor CSV data.')
parser.add_argument('filename', type=str, help='Input CSV file path')
parser.add_argument('-o', '--output', type=str, default=None, help='Output PDF file path')

args = parser.parse_args()

try:
    data=pd.read_csv(args.filename, encoding='iso-8859-15', delimiter=";", decimal=",")
except FileNotFoundError:
    print(f"Error: File '{args.filename}' not found.")
    exit(1)

first = data.iloc[0,6]
last = data.iloc[-1,6]

print (first, last)

summary = data.groupby(data.columns[0])[data.columns[5]].sum().reset_index()
summary.columns = ['Tositelaji', 'Summa']

grand_total = pd.DataFrame({
    'Tositelaji': ['Yhteensä'],
    'Summa': [summary['Summa'].sum()]
})

summary_with_total = pd.concat([summary, grand_total], ignore_index=True)

summary=summary_with_total.to_html(classes="summary-table")

table=data.to_html()

html_string = f'''
<html>
  <head><title>Ostolaskuraportti</title></head>
  <body>
    <h3>Ostolaskuraportti {first} - {last}</h3>
    {summary}
    {table}
  </body>
</html>
'''

if args.output == None:
    output_file = f'report_{first}-{last}.pdf'
else:
    output_file = args.output

HTML(string=html_string).write_pdf(output_file, stylesheets=['static/css/style.css'])
