This file will act as the devlog for this assignment.  While not technically required it will document my overall notes and process throughout writing the code along with debugging.

I've so far created a flowchart diagram as well as UML diagrams to help plan my approach here.  

The overall plan is:

Move through preprocessing steps:
    Load news file
    Remove tweet ID/timestamp
    Remove @mentions
    Convert #hashtags to text
    Remove URLs
    Convert to lowercase

Call K-means algorithm:
    Select K initial centroids randomly from tweets
    Assign each tweet to nearest centroid using Jaccard Distance
    Update centroid: Find tweet in cluster with min distance to others
        Check if centroid changed:
        Yes:
            Go back to assigning nearest centroid with jaccard distance
        No:
            Calc sum of squared error

Repeat for 5 dif values of K
Generate a table of results
    K, SSE, Cluster Sizes


Now for the UML side we have a few classes I intend to work on.

DataPreprocessor
    Handles Preprocessing work detailed above
KMeansClustering
    Will handle actual K-means algo work, detailed above
ExperimentRunner
    Program driver
Tweet
    Should act as just a way to organize tweet attributes
