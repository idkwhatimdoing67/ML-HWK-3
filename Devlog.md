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

Entry 6:
Wrote the experiment runner class, just need to organize the file and get a main class going.
Adjusted k-means, self.tweets is not a list of tweets
Get an error where distances is not being populated
    Was a typo in my fit method, centroid to centroids


Entry 7:

Below is the successful test, this will be included in the official README file as described by the assignment.

Loading/Pre-processing
Running K-means for K=5...
Running K-means for K=10...
Running K-means for K=15...
Running K-means for K=20...
Running K-means for K=25...

==================================================
Value of K   | SSE        | Size of each cluster
--------------------------------------------------
5            | 3885.6742  | 1: 1290 tweets
             |            | 2: 351 tweets
             |            | 3: 1856 tweets
             |            | 4: 790 tweets
             |            | 5: 432 tweets
--------------------------------------------------
10           | 3787.6036  | 1: 488 tweets
             |            | 2: 558 tweets
             |            | 3: 881 tweets
             |            | 4: 43 tweets
             |            | 5: 195 tweets
             |            | 6: 230 tweets
             |            | 7: 1225 tweets
             |            | 8: 445 tweets
             |            | 9: 292 tweets
             |            | 10: 362 tweets
--------------------------------------------------
15           | 3754.7885  | 1: 375 tweets
             |            | 2: 130 tweets
             |            | 3: 1716 tweets
             |            | 4: 132 tweets
             |            | 5: 98 tweets
             |            | 6: 215 tweets
             |            | 7: 474 tweets
             |            | 8: 199 tweets
             |            | 9: 401 tweets
             |            | 10: 82 tweets
             |            | 11: 185 tweets
             |            | 12: 176 tweets
             |            | 13: 148 tweets
             |            | 14: 81 tweets
             |            | 15: 307 tweets
--------------------------------------------------
20           | 3657.0698  | 1: 638 tweets
             |            | 2: 973 tweets
             |            | 3: 385 tweets
             |            | 4: 118 tweets
             |            | 5: 116 tweets
             |            | 6: 200 tweets
             |            | 7: 283 tweets
             |            | 8: 111 tweets
             |            | 9: 497 tweets
             |            | 10: 122 tweets
             |            | 11: 189 tweets
             |            | 12: 182 tweets
             |            | 13: 48 tweets
             |            | 14: 27 tweets
             |            | 15: 22 tweets
             |            | 16: 285 tweets
             |            | 17: 101 tweets
             |            | 18: 25 tweets
             |            | 19: 126 tweets
             |            | 20: 271 tweets
--------------------------------------------------
25           | 3610.1581  | 1: 654 tweets
             |            | 2: 43 tweets
             |            | 3: 139 tweets
             |            | 4: 60 tweets
             |            | 5: 83 tweets
             |            | 6: 988 tweets
             |            | 7: 160 tweets
             |            | 8: 304 tweets
             |            | 9: 40 tweets
             |            | 10: 328 tweets
             |            | 11: 122 tweets
             |            | 12: 123 tweets
             |            | 13: 71 tweets
             |            | 14: 167 tweets
             |            | 15: 47 tweets
             |            | 16: 146 tweets
             |            | 17: 293 tweets
             |            | 18: 183 tweets
             |            | 19: 18 tweets
             |            | 20: 157 tweets
             |            | 21: 147 tweets
             |            | 22: 166 tweets
             |            | 23: 62 tweets
             |            | 24: 175 tweets
             |            | 25: 43 tweets


