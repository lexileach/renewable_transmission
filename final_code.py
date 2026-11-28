
# importing modules
print("Importing module")
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import argparse

print("Building arguments")
parser = argparse.ArgumentParser(
        description="A program that makes an Atlas of renewable energy locations (hydro, solar, & wind) and their proximity to transmission lines."
    )
parser.add_argument("state", help="The STATE code: for example, North Carolina is 'NC'")
parser.add_argument("renewable_type", help="The renewable type to be plotted across the state in relation to transmission lines.")
parser.add_argument("min_voltage", type=int, help="The minimum voltage desired for transmission line analysis.")
args = parser.parse_args()
state = args.state
renewable_type = args.renewable_type
min_voltage = args.min_voltage

# distance threshold 
print("Setting distance threshold")
distance_threshold = 3


# ## Building Base Map
print("Building base map")
# getting the US census data
url_0 = "https://www2.census.gov/geo/tiger/GENZ2024/shp/"
url_county = "cb_2024_us_county_500k.zip"
url_state = "cb_2024_us_state_500k.zip"

# state and counties
states = gpd.read_file(url_0 + url_state)
counties = gpd.read_file(url_0 + url_county)

# crs
states = states.to_crs(epsg=2163)
counties = counties.to_crs(epsg=2163)

# selecting state
selected_state = states[states["STUSPS"] == state].copy()

# state name
state_name = selected_state["NAME"].iloc[0]
statefp = selected_state["STATEFP"].iloc[0]

# counties
state_counties = counties[counties["STATEFP"] == statefp].copy()
state_counties = state_counties.sort_values("NAME").reset_index(drop=True)

# boundary
state_boundary = selected_state.geometry.iloc[0]


# ## Renewable Counts
print("Calculating the number of renewables per state and county")
# select renewable dataset
if renewable_type == "wind":
    renewables = gpd.read_file("wind energy/data/wind_turbines.geojson")
    renewables = renewables[["p_name", "geometry"]].copy()

elif renewable_type == "solar":
    renewables = gpd.read_file("solar/data/solar_clean.geojson")
    renewables = renewables[["p_name", "geometry"]].copy()

elif renewable_type == "hydro":
    renewables = gpd.read_file("hydropower/data/hydro_clean.geojson")
    renewables = renewables[["name", "geometry"]].copy()

# crs
renewables = renewables.to_crs(epsg=2163)

# select locations within the state
renewables = renewables[renewables.geometry.intersects(state_boundary)].copy()


# spatial join
renewables = gpd.sjoin(renewables, state_counties[["NAME", "geometry"]], how="inner", predicate="within")

# rename county column
renewables = renewables.rename(columns={"NAME": "county"})

# filter column and clean columns
renewables = renewables.drop(columns=["index_right"])
renewables = renewables.reset_index(drop=True)


# ## Transmission Line Proximity
print("Measuring proximity between renewable and transmission lines")
# transmission files based on minimum voltage
transmission_files = {
    69: [
        "transmission line/data/transmission_69_114.geojson",
        "transmission line/data/transmission_115_229.geojson",
        "transmission line/data/transmission_230_plus.geojson"
    ],

    115: [
        "transmission line/data/transmission_115_229.geojson",
        "transmission line/data/transmission_230_plus.geojson"
    ],

    230: [
        "transmission line/data/transmission_230_plus.geojson"
    ]
}


# load data
transmission_list = []

# transmission near the state's borders
search_area = state_boundary.buffer(50000)

for file in transmission_files[min_voltage]:
    lines = gpd.read_file(file)
    lines = lines.to_crs(epsg=2163)
    lines = lines[lines.geometry.intersects(search_area)].copy()
    transmission_list.append(lines[["geometry"]])

# combine selected datasets into one GeoDataFrame
transmission = gpd.GeoDataFrame(
    pd.concat(transmission_list, ignore_index=True),
    geometry="geometry",
    crs="EPSG:2163"
)


# 3 km buffer around transmission lines
transmission_buffer = transmission.copy()
transmission_buffer["geometry"] = transmission_buffer.geometry.buffer(distance_threshold * 1000)


# renewables that intersect transmission buffer
near_renewables = gpd.sjoin(renewables, transmission_buffer[["geometry"]], how="inner", predicate="intersects")

# Classify all renewable locations
renewables["near"] = renewables.index.isin(near_renewables.index)

# Check results
print("Total locations:", len(renewables))
print("Near transmission:", renewables["near"].sum())
print("Far from transmission:", (~renewables["near"]).sum())


# ## Map
print("Defining map area")
def county_map(county, ax):
    selected = state_counties[state_counties["NAME"] == county]
    county_boundary = selected.geometry.iloc[0]
    selected.plot(ax=ax, edgecolor="black", facecolor="whitesmoke")

    county_lines = transmission[transmission.geometry.intersects(county_boundary)]

    if not county_lines.empty:
        county_lines.plot(ax=ax, color="steelblue", linewidth=0.8)

    county_points = renewables[renewables["county"] == county]

    near_points = county_points[county_points["near"]]
    far_points = county_points[~county_points["near"]]

    if not near_points.empty:
        near_points.plot(
            ax=ax,
            color="forestgreen",
            markersize=8,
            label="Near"
        )

    if not far_points.empty:
        far_points.plot(
            ax=ax,
            color="darkorange",
            markersize=8,
            label="Far"
        )

    ax.legend(loc="lower left")
    ax.set_axis_off()


def locator_map(county, ax):
    selected = state_counties[state_counties["NAME"] == county]
    state_counties.plot(ax=ax, edgecolor="gray", facecolor="white")
    selected.plot(ax=ax, edgecolor="black", facecolor="forestgreen")
    ax.set_axis_off()


# ## Pie Chart of Near/Far Renewables
print("Developing pie chart of renewable near and far from transmission lines")
def county_pie(county, ax):
    selected = renewables[renewables["county"] == county]

    near_count = selected["near"].sum()
    far_count = len(selected) - near_count

    ax.pie(
        [near_count, far_count],
        labels=["Near", "Far"],
        colors=["forestgreen", "darkorange"],
        autopct="%.1f%%",
        startangle=90
    )

    ax.set_title("Transmission Proximity")


# ## Information Section
print("Adding detailed info section")
def county_info(county, ax):
    selected = renewables[renewables["county"] == county]

    total = len(selected)
    near_count = selected["near"].sum()
    far_count = total - near_count

    info = (
        f"Renewable Type: {renewable_type.title()}\n\n"
        f"Total Locations: {total:,}\n"
        f"Near Transmission: {near_count:,}\n"
        f"Far From Transmission: {far_count:,}\n\n"
        f"Minimum Voltage: {min_voltage} kV\n"
        f"Near Threshold: {distance_threshold} km"
    )

    ax.text(
        0.05, 0.90,
        info,
        transform=ax.transAxes,
        fontsize=13,
        va="top"
    )

    ax.set_axis_off()


# ## Creating Figure
print("Generating figure")
def state_figure(pdf):
    fig = plt.figure(figsize=(12,8))

    ax_map = fig.add_axes([0.05, 0.18, 0.55, 0.65])
    ax_pie = fig.add_axes([0.65, 0.48, 0.30, 0.30])
    ax_info = fig.add_axes([0.65, 0.12, 0.30, 0.32])

    selected_state.plot(ax=ax_map, color="whitesmoke", edgecolor="black")
    state_counties.boundary.plot(ax=ax_map, color="gray", linewidth=0.3)

    # transmission buffers
    transmission_buffer.plot(
        ax=ax_map,
        color="lightblue",
        alpha=0.4
    )

    # transmission lines
    transmission.plot(
        ax=ax_map,
        color="blue",
        linewidth=0.5
    )

    # near and far renewable locations
    near_points = renewables[renewables["near"]]
    far_points = renewables[~renewables["near"]]

    if not near_points.empty:
        near_points.plot(
            ax=ax_map,
            color="forestgreen",
            markersize=5,
            label="Near"
        )

    if not far_points.empty:
        far_points.plot(
            ax=ax_map,
            color="darkorange",
            markersize=5,
            label="Far"
        )

    # Keep the map focused on the selected state
    xmin, ymin, xmax, ymax = selected_state.total_bounds
    ax_map.set_xlim(xmin, xmax)
    ax_map.set_ylim(ymin, ymax)

    ax_map.set_axis_off()

    if not renewables.empty:
        ax_map.legend(loc="lower left")

    # pie chart
    total = len(renewables)
    near = renewables["near"].sum()
    far = total - near

    ax_pie.pie(
        [near, far],
        labels=["Near", "Far"],
        colors=["forestgreen", "darkorange"],
        autopct="%.1f%%",
        startangle=90
    )

    ax_pie.set_title("Transmission Proximity")

    # state info
    info = (
        f"Renewable Type: {renewable_type.title()}\n\n"
        f"Total Locations: {total:,}\n"
        f"Near Transmission: {near:,}\n"
        f"Far From Transmission: {far:,}\n\n"
        f"Minimum Voltage: {min_voltage} kV\n"
        f"Buffer Distance: {distance_threshold} km"
    )

    ax_info.text(
        0.05, 0.90,
        info,
        transform=ax_info.transAxes,
        fontsize=13,
        va="top"
    )

    ax_info.set_axis_off()

    # Page heading
    fig.text(
        0.05, 0.94,
        f"{state_name} / Renewable Energy Atlas",
        fontsize=11,
        color="forestgreen"
    )

    fig.text(
        0.05, 0.87,
        "Statewide Overview",
        fontsize=28,
        fontweight="bold"
    )

    # Footer
    fig.text(
        0.05, 0.03,
        "Sources: U.S. Census Bureau; U.S. Geological Survey; U.S. Climate Resilience Toolkit; U.S. Fish & Wildlife Service",
        fontsize=9,
        color="gray"
    )

    pdf.savefig(fig)
    plt.close(fig)


def county_figure(county, pdf):
    fig = plt.figure(figsize=(12, 8))

    ax_county = fig.add_axes([0.05, 0.23, 0.55, 0.54])
    ax_locator = fig.add_axes([0.05, 0.08, 0.25, 0.12])
    ax_pie = fig.add_axes([0.65, 0.48, 0.30, 0.30])
    ax_info = fig.add_axes([0.65, 0.12, 0.30, 0.32])

    county_map(county, ax_county)
    locator_map(county, ax_locator)
    county_pie(county, ax_pie)
    county_info(county, ax_info)

    # Page heading
    fig.text(
        0.05, 0.94,
        f"{state_name} / Renewable Energy Atlas",
        fontsize=11,
        color="forestgreen"
    )

    fig.text(
        0.05, 0.87,
        f"{county} County",
        fontsize=28,
        fontweight="bold"
    )

    # Footer
    fig.text(
        0.05, 0.03,
        "Sources: U.S. Census Bureau; U.S. Geological Survey; U.S. Climate Resilience Toolkit; U.S. Fish & Wildlife Service",
        fontsize=9,
        color="gray"
    )

    pdf.savefig(fig)
    plt.close(fig)

print("Creating pdf")
# counties containing renewable locations
county_names = sorted(renewables["county"].unique())

# name the PDF
pdfname = f"{state}_{renewable_type}_{min_voltage}kv_atlas.pdf"

# atlas
with PdfPages(pdfname) as pdf:
    state_figure(pdf)
    for county in county_names:
        county_figure(county, pdf)

print("Done!")

