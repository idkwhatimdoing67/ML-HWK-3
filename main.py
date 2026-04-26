import re
import random
class Tweet:
    # Stores tweet as unordered set of words for Jaccard Distance
    def __init__(self, tweet_id: str, words: set):
        self.tweet_id = tweet_id
        self.words = words
    
    def get_words(self) -> set:
        return self.words
    
    def __repr__(self):
        # Added in for viewing cluster contents easily
        return f"Tweet(ID: {self.tweet_id}, Word Count: {len(self.words)})"


class DataPreprocessor:
    # Will hand the preprocessing steps for the reuter_health data
    def __init__(self, file_path):
        self.file_path = file_path
    
    def clean_text(self, text):
        text = re.sub(r'http\S+', '', text) # Remove urls
        text = re.sub(r'@\w+', '', text) # Remove @ mentions
        text = text.replace('#', '') # Remove # symbols
        text = text.lower() # Lowercase conversion
        return set(text.split()) # Returns a set
    
    def get_preprocessed_tweets(self):
        # Read file and return list of Tweet objects
        processed_tweets = []
        
        # Run file i/o in try/except block
        try:
            with open(self.file_path, 'r', encoding='utf-8', errors='ignore') as file:
                for line in file:
                    parts = line.strip().split('|', 2)

                    if len(parts) == 3:
                        tweet_id = parts[0]
                        raw_text = parts[2]
                        
                        cleaned_words = self.clean_text(raw_text)
                        
                        #Adds tweet if there are words after cleaning process
                        if cleaned_words:
                            processed_tweets.append(Tweet(tweet_id, cleaned_words))
        except FileNotFoundError:
            print(f"Error: The file '{self.file_path}' was not found.")
            
        return processed_tweets

   
class KMeansClustering:
    def __init__(self, k, tweets):
        self.k = k
        self.tweets = tweets[]
        self.centroids = []
        self.clusters = {} # The dict will store the centroid index
    
    def jaccard_distance(self, set_a, set_b):
        # Finds difference between two sets: 1 - (Intersect/Union)
        intersection = len(set_a.intersection(set_b))
        union = len(set_a.union(set_b))
        if union == 0:
            return 1.0
        return 1.0 - (intersection/union)
    
    def assign_clusters(self):
        # Assigns each tweet to nearest centroid, will return true if assignments change
        new_clusters = {i: [] for i in range(self.k)}
        changed = False
        
        for tweet in self.tweets:
            # Calc distance from tweet to every centroid
            distances = [self.jaccard_distance(tweet.words, c.words) for c in self.centroids]
            closest_index = distances.index(min(distances))
            new_clusters[closest_index].append(tweet)
        
        if self.clusters != new_clusters:
            changed = True
            self.clusters = new_clusters
        
        return changed
    
    def update_centroids(self):
        # Will find tweet in cluster with min distance to all others
        new_centroids = []
        for i in range(self.k):
            cluster_tweets = self.clusters[i]
            
            if not cluster_tweets:
                # If cluster empty we keep prev centroid
                new_centroids.append(self.centroids[i])
                continue
            
            # Initialize a min
            best_tweet = cluster_tweets[0]
            min_total_dist = float('inf')

            for t1 in cluster_tweets:
                # We compare sum of jaccard distances of candidate tweet, t1, to all other tweets (defined as t2 and looped)
                total_dist = sum(self.jaccard_distance(t1.words, t2.words) for t2 in cluster_tweets) 
                if total_dist < min_total_dist:
                    min_total_dist = total_dist
                    best_tweet = t1
            
            new_centroids.append(best_tweet)
            
        self.centroids = new_centroids
        
    def fit(self, max_iterations=100):
        # Loop for algorithm
        
        # Select initial centroids
        self.centroid = random.sample(self.tweets, self.k)
        
        for _ in range(max_iterations):
            changed = self.assign_clusters() # assigns tweets to clusters
            
            # Update centroids based on new clusters
            old_centroid_ids = [c.tweet_id for c in self.centroids]
            self.update_centroids()
            new_centroid_ids = [c.tweet_id for c in self.centroids]
            
            # Stop if centroids don't change
            if old_centroid_ids == new_centroid_ids:
                break
    
    def calculate_sse(self):
        # Computes sum of squared error
        sse = 0
        for i in range(self.k):
            centroid_words = self.centroids[i].words
            for tweet in self.clusters[i]:
                dist = self.jaccard_distance(centroid_words, tweet.words)
                sse += (dist ** 2)
        return sse
            
            
class ExperimentRunner:
    def __init__(self, k_values, tweets):
        self.k_values = k_values
        self.tweets = tweets
        self.results = [] # Will store: (k, sse, cluster_size)
    
    def run_experiment(self):
        # Run k-means for each k in list
        for k in self.k_values:
            print(f"Running K-means for K={k}...")
            
            # Initialize/fit model
            model = KMeansClustering(k, self.tweets)
            model.fit()
            
            # Collect Metrics
            sse = model.calculate_sse()
            
            # Get size of each cluster
            cluster_sizes = {i + 1: len(model.clusters[i]) for i in range(k)}
            
            self.results.append({
                'k': k,
                'sse': sse,
                'sizes': cluster_sizes
            })
    
    def display_table(self):
        