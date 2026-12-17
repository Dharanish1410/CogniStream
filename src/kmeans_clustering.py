import csv
import random
import math
from pathlib import Path

INPUT_FILE = Path("data/processed/scored_sessions.csv")
OUTPUT_FILE = Path("data/processed/clustered_sessions.csv")
K = 3
random.seed(42)

# Read the dataset
with INPUT_FILE.open("r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

if len(rows) < K:
    raise ValueError("Dataset must contain at least 3 sessions.")

# Use two indicators, both already on a 0-100 scale
points = [
    (float(row["flow_state_score"]),
     float(row["cognitive_load_index"]))
    for row in rows
]

# Select three initial centroids
centroids = random.sample(points, K)

# Run K-Means
for iteration in range(100):
    clusters = [[] for _ in range(K)]

    for point in points:
        distances = [
            math.dist(point, centroid) for centroid in centroids
        ]
        cluster_id = distances.index(min(distances))
        clusters[cluster_id].append(point)

    new_centroids = []
    for i in range(K):
        if clusters[i]:
            avg_flow = sum(p[0] for p in clusters[i]) / len(clusters[i])
            avg_load = sum(p[1] for p in clusters[i]) / len(clusters[i])
            new_centroids.append((avg_flow, avg_load))
        else:
            new_centroids.append(centroids[i])

    movement = max(
        math.dist(centroids[i], new_centroids[i]) for i in range(K)
    )
    centroids = new_centroids

    if movement < 0.000001:
        break

# Assign final cluster IDs
assignments = []
for point in points:
    distances = [math.dist(point, c) for c in centroids]
    assignments.append(distances.index(min(distances)))

# Save each session with its cluster
for row, cluster_id in zip(rows, assignments):
    row["cluster_id"] = cluster_id + 1

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)

# Print cluster summary
print("\nK-MEANS CLUSTERING RESULTS")
print("Total sessions:", len(rows))
print("Number of clusters:", K)
print("Iterations:", iteration + 1)

for cluster_id in range(K):
    selected = [
        points[i] for i in range(len(points))
        if assignments[i] == cluster_id
    ]

    if selected:
        avg_flow = sum(p[0] for p in selected) / len(selected)
        avg_load = sum(p[1] for p in selected) / len(selected)

        print(f"\nCluster {cluster_id + 1}")
        print("Sessions:", len(selected))
        print(f"Average Flow State: {avg_flow:.2f}")
        print(f"Average Cognitive Load: {avg_load:.2f}")

print("\nSaved results to:", OUTPUT_FILE)
