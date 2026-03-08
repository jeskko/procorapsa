Simple payment report generator for Procountor.

Steps to export a suitable csv (assumes Finnish UI in Procountor):

- Raportointi - Maksuraportit - Lähtevien maksujen maksutapahtumaraportti
- Select appropriate date range
- Right click on bottom list, Avaa Excel, save

Usage:

Default: output pdf report as "maksuraportti_20260210-20260228.pdf" (first and last date in report)

# ./rep.py out.csv

Custom report filename

# ./rep.py -o report.pdf out.csv

If you want report to look nice in English, edit the template in the script.