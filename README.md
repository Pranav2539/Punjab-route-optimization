# Punjab Route Optimization

A small project to optimize delivery routes across major cities in Punjab using simple heuristic algorithms.

## Overview

The idea is to start with a basic route and then improve it.

* Initial route is generated using a greedy approach (Nearest Neighbor)
* Then it is improved using 2-opt swaps
* Distances are calculated using latitude and longitude (Haversine formula)
* Final route is visualized on an interactive map

## Dataset

The dataset contains coordinates of major cities in Punjab.

```
Location,Latitude,Longitude
Amritsar,31.6340,74.8723
...
```

## How to run

1. Install dependencies:

```
pip install -r requirements.txt
```

2. Run the script:

```
python main.py
```

3. Choose a starting city index when prompted

4. Open `route_map.html` to view the route on map

## Output

* Initial route and its distance
* Optimized route and its distance
* Distance improvement
* Interactive map showing the route

## Algorithms used

* Nearest Neighbor (greedy)
* 2-opt (local search)

## Notes

- Closed-loop route (vehicle returns to starting city)
- Heuristic-based approach (fast but not globally optimal)
- Built for small-scale logistics scenarios

