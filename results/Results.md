# Results & Evaluation

## Outputs 
The main output of this project is a PDF atlas showing the relationship between renewable energy locations and existing transmission lines. The program allows users to select a state, renewable energy type, and minimum transmission-line voltage (69, 115, or 230 kV). It then creates a 3 km buffer around the selected transmission lines and identifies renewable locations as either near (within the buffer) or far (outside the buffer).

The atlas begins with a statewide overview and is followed by pages for individual counties containing the selected renewable locations. The maps show transmission lines, their 3 km buffers, and renewable locations classified by proximity. Pie charts and summary information shows the proportion and number of locations in each category.

### Example of Statewide Output for North Carolina solar at 115 kV
![Statewide Renewable Energy Atlas](images/statewide_atlas.jpeg)

### Example of County Output for Alamance County, NC solar at 115 kV
![County Renewable Energy Atlas](images/county_atlas.jpeg)

### Link to Outputs:
https://github.com/lexileach/renewable_transmission/tree/main/results

## What the Results Show
The atlas helps identify how closely existing renewable energy locations are distributed around transmission infrastructure at ideal voltage levels identified by the National Renewable Energy
Laboratory. The statewide page gives an overall picture of each states' renewable energy makeup and ease of transmission, while county pages make local differences easier to see. The pie charts provide a comparison of how many locations fall within the 3 km buffer versus outside it.

Changing the minimum voltage also changes which transmission lines are included. For example, selecting 230 kV includes fewer lines than selecting 69 kV, so the analysis can show how proximity results change when only larger transmission corridors are examined. This addresses the project's goal of using an automated GIS workflow to compare renewable energy and transmission infrastructure across locations and energy types.

## Evaluating Accuracy and Usefulness
Some of the checks I did to ensure that the results reflected actual data-based realities included:
- **Coordinate systems:** Confirm that renewable locations and transmission lines have been converted to the same projected CRS before creating the 3,000 m buffers
- **Map inspection:** Compare the plotted points and buffers to confirm that locations labeled near fall inside a buffer and locations labeled far fall outside
- **Count checks:** Confirm that the number of near and far locations adds up to the total number of selected renewable locations, without counting a location twice when multiple buffers overlap
- **Voltage comparison:** Confirm that increasing the minimum voltage from 69 to 115 to 230 kV does not increase the number of locations classified as near
- **County and statewide consistency:** Confirm that counts across the included county pages add up to the statewide totals

## Limitations
This atlas is a preliminary analysis and not an actual determination of whether a renewable energy facility can connect to the grid. Several limitations affect its results:
- **Straight-line distance:** The 3 km buffers measure geographic proximity to transmission lines, not the actual route, cost, or feasibility of a grid connection. A nearby line may not have an available connection point or sufficient capacity.
- **3 km cutoff:** The 3 km distance is a project assumption, not a universal standard for renewable energy interconnection. Changing the cutoff would change the number and percentage of locations classified as near or far, even if the facilities and transmission lines stayed the same.
- **Geographic coverage:** The analysis covers only the contiguous United States, excluding Alaska, Hawaii, and U.S. territories.
- **Transmission data exclusions:** Lines with unknown voltage and lines rated below 69 kV are not included. Some facilities may therefore appear far from the selected transmission network even if other electrical infrastructure is nearby.
- **Different data years:** The datasets reflect different years (2024 and 2026), so the mapped renewable facilities and transmission lines do not necessarily represent the same point in time.
- **Wind counts:** Wind energy is counted by individual turbine, not by wind farm or total generating capacity. A single wind project may contribute multiple locations to the results.
- **Solar coverage:** The solar dataset includes large facilities only, so smaller solar installations are not represented.
- **Internet requirement:** The program downloads U.S. Census boundary data when it runs, so an internet connection is required.