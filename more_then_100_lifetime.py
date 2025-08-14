import pandas as pd

ratings_df = pd.read_csv('source/ml-latest-small/ratings.csv')

users_ratings_count = ratings_df['userId'].value_counts()
more_than_100rt_users = users_ratings_count.index[users_ratings_count > 100]

average_lifetime = (ratings_df[ratings_df['userId'].isin(more_than_100rt_users)]
                   .groupby('userId')['timestamp']
                   .agg(lambda x: x.max() - x.min())
                   .mean())
average_lifetime_days = average_lifetime / (60 * 60 * 24)
print(average_lifetime_days)