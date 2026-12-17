# K-Means Clustering Analysis

## Objective
The objective is to group developer work sessions based on Flow State Score and Cognitive Load Index using K-Means clustering.

## Dataset
- Source: data/processed/scored_sessions.csv
- Total sessions: 2,991
- Features used: flow_state_score and cognitive_load_index
- Number of clusters: 3

## Methodology
1. Loaded the scored session dataset using Python CSV.
2. Selected Flow State Score and Cognitive Load Index as clustering features.
3. Used Euclidean distance to measure similarity.
4. Initialized three centroids using a fixed random seed (42).
5. Reassigned sessions to their nearest centroid.
6. Recalculated centroids using cluster averages.
7. Repeated the process until convergence or 100 iterations.
8. Saved cluster assignments in clustered_sessions.csv.

## Results

| Cluster | Sessions | Average Flow State | Average Cognitive Load |
|---|---:|---:|---:|
| 1 | 433 | 31.08 | 69.62 |
| 2 | 1163 | 55.24 | 38.69 |
| 3 | 1395 | 73.47 | 18.34 |

The algorithm converged in 29 iterations.

## Key Observations
- Cluster 1 has the lowest average Flow State Score and highest average Cognitive Load Index.
- Cluster 2 represents an intermediate pattern across both indicators.
- Cluster 3 has the highest average Flow State Score and lowest average Cognitive Load Index.
- Cluster 3 contains the largest number of sessions.

## Limitations
- Three clusters were selected for exploratory analysis; the optimal cluster count was not independently established.
- Results depend on the selected features and initial centroid selection.
- Cluster patterns describe sessions, not individual developer ability or mental health.
- Further validation using alternative cluster counts and cluster-quality metrics is recommended.

## Output
The session-level cluster assignments are saved at:
data/processed/clustered_sessions.csv

## Reproducibility
Run the analysis from the repository root:

py -3.12 src/kmeans_clustering.py
