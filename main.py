import pandas as pd
import numpy as np
import math
import folium

df = pd.read_csv("punjab_locations.csv")


def distance(lat1, lon1, lat2, lon2):
    R = 6371
    lat1, lat2 = math.radians(lat1), math.radians(lat2)
    dlat = lat2 - lat1
    dlon = math.radians(lon2 - lon1)

    a = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1-a))


def build_matrix(df):
    n = len(df)
    mat = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j:
                mat[i][j] = distance(
                    df.iloc[i]['Latitude'], df.iloc[i]['Longitude'],
                    df.iloc[j]['Latitude'], df.iloc[j]['Longitude']
                )
    return mat


def nearest_neighbor(mat, start):
    n = len(mat)
    visited = [False]*n
    route = [start]
    visited[start] = True

    for _ in range(n-1):
        last = route[-1]
        nxt = np.argmin([mat[last][j] if not visited[j] else np.inf for j in range(n)])
        route.append(nxt)
        visited[nxt] = True

    route.append(start)
    return route


def route_distance(route, mat):
    return sum(mat[route[i]][route[i+1]] for i in range(len(route)-1))


def two_opt(route, mat):
    best = route[:]
    best_dist = route_distance(best, mat)

    improved = True
    while improved:
        improved = False
        for i in range(1, len(best)-2):
            for j in range(i+1, len(best)-1):
                if j-i == 1:
                    continue

                new = best[:]
                new[i:j] = best[j-1:i-1:-1]

                new_dist = route_distance(new, mat)
                if new_dist < best_dist:
                    best = new
                    best_dist = new_dist
                    improved = True
    return best


def plot_map(route, df):
    start_lat = df.iloc[route[0]]['Latitude']
    start_lon = df.iloc[route[0]]['Longitude']

    m = folium.Map(location=[start_lat, start_lon], zoom_start=7)

    coords = []

    for idx, i in enumerate(route):
        lat = df.iloc[i]['Latitude']
        lon = df.iloc[i]['Longitude']
        name = df.iloc[i]['Location']

        coords.append((lat, lon))

        if idx == 0:
            folium.Marker([lat, lon], popup=f"Start: {name}", icon=folium.Icon(color="green")).add_to(m)
        elif idx == len(route) - 1:
            folium.Marker([lat, lon], popup=f"End: {name}", icon=folium.Icon(color="red")).add_to(m)
        else:
            folium.Marker([lat, lon], popup=name).add_to(m)

    folium.PolyLine(coords, color="blue", weight=3).add_to(m)
    m.save("route_map.html")


mat = build_matrix(df)

print("\nAvailable cities:")
for i, city in enumerate(df['Location']):
    print(f"{i}: {city}")

start = int(input("\nEnter start city index: "))
if start < 0 or start >= len(df):
    print("Invalid index")
    exit()

initial = nearest_neighbor(mat, start)
optimized = two_opt(initial, mat)

start_city = df.iloc[start]['Location']

initial_dist = route_distance(initial, mat)
optimized_dist = route_distance(optimized, mat)

initial_names = [df.iloc[i]['Location'] for i in initial]
optimized_names = [df.iloc[i]['Location'] for i in optimized]

print("\nStart city:", start_city)

print("\nInitial route:")
print(" → ".join(initial_names))
print("Distance:", round(initial_dist, 2), "km")

print("\nOptimized route:")
print(" → ".join(optimized_names))
print("Distance:", round(optimized_dist, 2), "km")

print("\nImprovement:", round(initial_dist - optimized_dist, 2), "km")

plot_map(optimized, df)

print("\nMap saved as route_map.html")
