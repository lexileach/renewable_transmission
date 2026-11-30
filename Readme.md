# GEOG 592: Final Project
This repository contains final project progress and final deliverables focusing on automating the proximity of renewable energy sources to transmission lines in the United States.

## Authors
Hailey Rodriguez\
Lexi Leach\
Olivia Pozytko




# A- Project Name
Renewable Energy and Transmission Line Proximity

# B- Problem Addressed
The problem this project addresses is finding areas to improve transmission proximity from renewable energy projects to lower energy losses. Aka. from source to distribution

# C- The advantage of using python for this project ||ADD MORE!
Python was able to cut down time spent cleaning data and automated steps to make the process easier for each renewable energy source: hydro, wind, and solar

# D- List of Required Packages--
pandas, geopandas, matplotlib.pyplot, matplotlib.backends.backend_pdf, rasterio, pathlib, numpy

# E- Instructions for Running the Repeatable Code
## A- Project Name
Renewable Energy and Transmission Line Proximity

## B- Problem Addressed
The problem this project addresses is finding areas to improve transmission proximity from renewable energy projects to lower energy losses. Aka. from source to distribution

## C- The advantage of using python for this project ||ADD MORE!
Python was able to cut down time spent cleaning data and automated steps to make the process easier for each renewable energy source: hydro, wind, and solar

## D- List of Required Packages--
pandas, geopandas, matplotlib.pyplot, matplotlib.backends.backend_pdf, rasterio, pathlib, numpy

## E- Instructions for Running the Repeatable Code
Inputs 1. State - State Code ex. "KS","NC" 2. Renewable Type - "solar" , "wind" , "hydro" 3. Minimum Voltage -69, 115, 230

Expected Output 1. PDF Atlas - renewable project by state - proximity of project to transmission - renewable energy potential

# F- Links to Code Data sets
1. wind_turbines.geojson
## F- Links to Code Data sets
wind_turbines.geojson
This data set provides onshore and offshore wind turbine locations in the US. This will be used to plot each wind turbine's proximate location, so we can measure the distance to a transmission line.
Source: https://energy.usgs.gov/uswtdb/data/

2. hydro_clean.geojson
This data provides hydro facility locations in the US. This will be used to plot each facility to measure the distance from facility to transmission line Source https://toolkit.climate.gov/tool/hydrogis-viewer

3. solar_us.geojson
This data provides solar facilitiy locations in the US. This will be used to plot each facility to measure the distance from facility to transmission line. Source https://energy.usgs.gov/uspvdb/ A. 

4. solar_ghi_lower48.tif
This data provides a .tif file that used rasterio to read Solar Atlas raster data and turn it into a numpy array. This cleaned .tif file shows solar irradance in the United states Source https://globalsolaratlas.info/download/world

5. transmission_lines.geojson
This data provide the framework on the US grid with transmission lines spanning the entire country. Source: https://gis-fws.opendata.arcgis.com/datasets/fws::us-electric-power-transmission-lines/about

# G- A link to at least one usage example and its resulting output.
# H Contributions

## G- A link to at least one usage example and its resulting output.
H Contributions
Hailey Rodriguez\ I created a branch for each energy type so we could each work on our own data without overwriting anyone else's. I found the hydropower data, Oak Ridge National Laboratory's Existing Hydropower Assets Plant Database (2026), and the transmission line data, the U.S. Electric Power Transmission Lines dataset (2024). I also helped find the USGS U.S. Wind Turbine Database and ruled out a handful of datasets that turned out to be outdated. For the hydropower data, I kept and renamed the important columns, turned latitude and longitude into geographic points and removed plants outside the contiguous US. Then I calculated each plant's distance to its nearest transmission line, grouped those distances into ranges and made the hydropower maps, including the national map of how far each plant sits from the grid. Finally, I merged my hydropower branch into main, cleaned up the hydropower folder and wrote up the hydropower data documentation.

Lexi Leach\

Olivia Pozytko\ Worked on cleaning the solar facilities data set and mapping solar irradance. Solar Irradance map can be used to show solar potential in places where solar is abundant. I used AI to create the solar irradance map because the data set was so large and I wasn't sure what to do. AI used rasterio, a package that reads raster data and creates numpy arrays. After the numpy array was created, I was able to clip the US Solar Irradance data to the solar facilities map to see where solar is abundant and where solar has the potential to be used as an energy source.