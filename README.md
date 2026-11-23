# GEOG 592: Final Project
This repository contains final project progress and final deliverables focusing on automating the proximity of renewable energy sources to transmission lines in the United States.

## Authors
Hailey Rodriguez\
Lexi Leach\
Olivia Pozytko\

# A- Renewable Energy and Transmission Line Proximity 

# B- The problem this project addresses is finding areas to improve transmission proximity from renewable energy projects to lower energy losses. Aka. from source to distribution 

# C- The advantage of using python for this project is cut down time spent cleaning data. Another advantage is we were able to automate these steps to make the process easier for each renewable energy source: hydro, wind, and solar

# D- List of Required Packages: pandas, geopandas, matplotlib.pyplot, matplotlib.backends.backend_pdf, rasterio, pathlib, numpy

# E-  Instructions for Running the Repeatable Code  
Inputs
    1. State
        - State Code ex. "KS","NC" 
    2. Renewable Type
        - "solar" , "wind" , "hydro"
    3. Minimum Voltage
        -69, 115, 230 

Expected Output 
    1. PDF Atlas 
        - renewable project by state 
        - proximity of project to transmission 
        - renewable energy potential 

# F- Links to Code Data sets