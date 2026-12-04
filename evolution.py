import csv
from bokeh.plotting import figure, show, output_file
from bokeh.models import ColumnDataSource, HoverTool


years = []
windows_share = []
macos_share = []
linux_share = []


with open('market_share.csv', mode='r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        years.append(int(row['Year']))
        windows_share.append(float(row['Windows']))
        macos_share.append(float(row['MacOS']))
        linux_share.append(float(row['Linux']))


source = ColumnDataSource(data={
    'years': years,
    'windows': windows_share,
    'macos': macos_share,
    'linux': linux_share
})


output_file("os_desktop_usage.html")


p = figure(
    title="Desktop OS usage percentage comparison(2016-2025)",
    x_axis_label="Year",
    y_axis_label="Usage percentage (%)",
    width=800,
    height=450
)

# Draw lines for each operating system
p.line(x='years', y='windows', source=source, line_width=3, color='blue', legend_label="Windows")
p.line(x='years', y='macos', source=source, line_width=3, color='gray', legend_label="macOS/OS X")
p.line(x='years', y='linux', source=source, line_width=3, color='orange', legend_label="Linux")

hover = HoverTool(tooltips=[
    ("Year", "@years"),
    ("Windows", "@windows{0.00}%"),
    ("macOS/Os X", "@macos{0.00}%"),
    ("Linux", "@linux{0.00}%")
])
p.add_tools(hover)


show(p)