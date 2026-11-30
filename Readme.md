# GEOG 592: Final Project
This repository contains our final project on renewable energy facilities and their proximity to transmission lines in the United States.

## Authors
Hailey Rodriguez\
Lexi Leach\
Olivia Pozytko

## Project Name
Renewable Energy and Transmission Line Proximity

## Problem Addressed
This project examines how close existing renewable energy facilities are to electrical transmission lines. Access to transmission infrastructure is an important consideration for renewable energy development, but renewable facility and transmission data come from different sources and can be difficult to compare. Our program identifies wind, solar, or hydropower locations within 3 km of selected transmission lines and maps the results by state and county.

## Advantages of Using Python
Python makes it easier to clean large datasets and repeat the same analysis for different states and renewable energy types. Instead of manually filtering data, creating transmission buffers, counting nearby facilities, and making maps each time, the program automates these steps. This also helps keep the analysis consistent across different user inputs and makes it easier to update when new data become available. Further, the program allows for non-GIS adept users to evaluate renewable proximity to transmission without using complex GIS softwares like ARCGIS or QGIS.

## Required Packages
- pandas
- geopands
- matplotlib (matplotlin.pyplot and PdfPages)
- numpy
- rasterio (for solar irradiance data)
- argparse
- pathlib

## Instructions for Running the Code
1. Download or clone the repository and open the project in VS Code.
2. Make sure the renewable energy and transmission GeoJSON files are in the file locations expected by the script ("data" folder in each renewable's folder--ex. wind/data/wind_turbines.geojson).
3. Install the required packages if needed.
4. Run the Python script with three inputs:
    - State: two-letter state abbreviation, such as NC
    - Renewable type: wind, solar, or hydro
    - Minimum transmission voltage: 69, 115, or 230
### Example
```python
python3 final_code.py NC wind 115
```
This example analyzes wind turbine locations in North Carolina relative to transmission lines with 115 kV or higher. The program creates a 3 km buffer around the selected lines, identifies renewable locations as near or far, and generates a PDF atlas. The atlas includes a statewide map and county pages with maps, pie charts, and counts of near and far locations. Internet access is needed to download U.S. Census boundary data when running the program.

## Data Sources
1. wind_turbines.geojson
This data set provides onshore and offshore wind turbine locations in the US. This will be used to plot each wind turbine's proximate location, so we can measure the distance to a transmission line.\
**Source:** https://energy.usgs.gov/uswtdb/data/

2. hydro_clean.geojson
This data provides hydro facility locations in the US. This will be used to plot each facility to measure the distance from facility to transmission lines.\
**Source:** https://toolkit.climate.gov/tool/hydrogis-viewer

3. solar_us.geojson
This data provides large-scale solar facilitiy locations in the US. This will be used to plot each facility to measure the distance from facility to transmission lines.\
**Source:** https://energy.usgs.gov/uspvdb/ 

4. solar_ghi_lower48.tif
This data provides a .tif file that used rasterio to read Solar Atlas raster data and turn it into a numpy array. This cleaned .tif file shows solar irradance in the United States.\ 
**Source:** https://globalsolaratlas.info/download/world

5. transmission_lines.geojson
This data provide the framework on the US grid with transmission lines spanning the entire country. We separated the data into 69–114 kV, 115–229 kV, and 230+ kV files.\
**Source:** https://gis-fws.opendata.arcgis.com/datasets/fws::us-electric-power-transmission-lines/about

6. U.S. Census Bureau cartographic boundary files\
**Source:** https://www.census.gov/geographies/mapping-files/time-series/geo/cartographic-boundary.html

## Usage Example
### Example 
```python
python3 final_code.py NC wind 115
```
#### Statewide Output for North Carolina solar at 115 kV
![Statewide Renewable Energy Atlas](results/images/statewide_atlas.jpeg)

#### County Output for Alamance County, NC solar at 115 kV
![County Renewable Energy Atlas](results/images/county_atlas.jpeg)

#### Atlas
![Statewide Renewable Energy Atlas](results/pdfs/NC_solar_115kv_atlas.pdf)

## Contributions
**Hailey Rodriguez:** I created a branch for each energy type so we could each work on our own data without overwriting anyone else's. I found the hydropower data, Oak Ridge National Laboratory's Existing Hydropower Assets Plant Database (2026), and the transmission line data, the U.S. Electric Power Transmission Lines dataset (2024). I also helped find the USGS U.S. Wind Turbine Database and ruled out a handful of datasets that turned out to be outdated. For the hydropower data, I kept and renamed the important columns, turned latitude and longitude into geographic points and removed plants outside the contiguous US. Then I calculated each plant's distance to its nearest transmission line, grouped those distances into ranges and made the hydropower maps, including the national map of how far each plant sits from the grid. Finally, I merged my hydropower branch into main, cleaned up the hydropower folder and wrote up the hydropower data documentation. I used Claude (Anthropic) to help clean the hydropower data, fix errors in my code and change the colors on my maps.

**Lexi Leach:** Cleaned and mapped the wind turbine and transmission line data. Organized transmission lines into voltage ranges and developed the 3 km buffer analysis used to classify renewable locations as near or far. Worked on the statewide and county maps, proximity pie charts, PDF atlas, and conversion of the notebook to a Python script with command-line inputs.

**Olivia Pozytko:** Worked on cleaning the solar facilities data set and mapping solar irradance. Solar Irradance map can be used to show solar potential in places where solar is abundant. I used AI to create the solar irradance map because the data set was so large and I wasn't sure what to do. AI used rasterio, a package that reads raster data and creates numpy arrays. After the numpy array was created, I was able to clip the US Solar Irradance data to the solar facilities map to see where solar is abundant and where solar has the potential to be used as an energy source.

## Acknowledgements
Our atlas structure was adapted from the GEOG 592 Jupyter Notebook-to-Python class example, including its mapping functions, PDF export, and argparse approach. We also used ChatGPT and Claude for help with debugging, organizing the transmission-buffer and atlas workflow, and editing documentation.