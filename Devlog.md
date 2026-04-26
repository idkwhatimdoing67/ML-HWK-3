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



Entry 2:
Experimented with environment setup to see if I couldn't just call the UCMLRepo API for the data.
Apparently not, I've downloaded directly and included the reuters_health.txt file direct in the assignment repo.
Currently working now on writing the skeletons for my classes and building those up.

Starting with Tweet Class:
Vars: Tweet_Id, Words
Methods: get_words, init


Entry 3:
Got tweet class working and added the Regular Expression library for ease of working with urls.
    (Hopefully working, it's built but not tested)

Going to start the DataPreprocessor Class:
Var: File_path
Methods: init(string file_path), clean_text(text: str) -> set, get_processed_tweets -> list<Tweet>

Entry 4:
Got the preprocessing class done, moving to K-means:
Var: int k, List tweets, List centroids, dict clusters
Methods:
init (Take init vars)
jaccard_distance
assign_clusters 
update_centroids
fit
calc_sse

Entry 5:
Worked through writing the K-means class, finished the last few methods.  Once the final class is written I can work on testing/tweaking the mistakes I likely wrote into this.

Final class to work on is the ExperimentRunner class:
Vars: k_values (list), results(list)
Methods: Init, run_experiment, display_table



