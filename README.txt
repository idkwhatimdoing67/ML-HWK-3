This is the MLHWK Part 2 code, written by Colin McDill, CAM220001

This file will also be downloaded from github and should have the commit-history included within.

Files included:
Devlog.md, Includes some development notes for the code
reuters_health.txt, The data file downloaded from the MLRepo library
main.py, This is the singular code file written for this assignment

How to run:
Write in the terminal: python3 main.py

Imports used:
Regular Expressions, RE: Used for file cleaning
Random: Used for generating random values

Final Output:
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
