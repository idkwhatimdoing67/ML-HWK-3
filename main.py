from ucimlrepo import fetch_ucirepo 

# Fetch dataset using its ID (438)
health_news_in_twitter = fetch_ucirepo(id=438) 
  
# Data is returned as pandas dataframes
df = health_news_in_twitter.data.features 
print(df.head())