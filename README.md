# Intelligent Campus Management and Navigation System

**University:** Lahore Garrison University (LGU)  
**Course:** AI Python  
**Group:** See `GROUP_MEMBERS.txt`

## Project overview
A Python + Streamlit demonstration that stores campus facility records, visualises a weighted graph, finds routes using BFS, DFS, Uniform Cost Search (UCS), and Greedy Best-First Search, and provides dataset preprocessing and exploratory data analysis (EDA).

## Features
- Campus graph stored as JSON using an adjacency-list representation.
- BFS: fewest edges in an unweighted graph.
- DFS: depth-first route exploration.
- UCS: minimum accumulated distance or time for non-negative edge costs.
- Greedy Best-First: prioritises the straight-line heuristic; not guaranteed optimal.
- Facility CSV dataset with preprocessing for whitespace, missing text, duplicate IDs/names, and empty names.
- EDA page with facility/category counts and a bar chart.
- Streamlit pages for navigation, comparison, algorithm learning, graph management, and dataset analytics.

## Run on Windows
```bat
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Dataset and route accuracy notice
The included six-row facility CSV and graph are starter/demo data. Facility names should be confirmed by the group. Graph coordinates are illustrative plotting positions, not surveyed GPS coordinates. Distances and walking times are example estimates, not verified LGU measurements. The Computer Science Department is described as being inside the Main University Building and is therefore not represented as a separate outdoor route node. Replace example values with measured campus data before claiming real-world navigation accuracy.

## Preprocessing
The EDA page's **Run preprocessing** button creates `data/facilities_cleaned.csv` and `data/preprocessing_report.txt`. It trims text fields, fills missing text values, removes duplicate facility IDs/names, and excludes empty names.

## Search algorithm comparison
BFS and DFS are traversal strategies. UCS minimises the accumulated edge cost. Greedy Best-First Search selects the next node using Euclidean heuristic distance to the goal and may not return the lowest-cost route.

## Group members
See `GROUP_MEMBERS.txt`.
