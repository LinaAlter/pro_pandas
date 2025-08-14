import pandas as pd
import re


all_urls_df = pd.read_csv('source/URLs.txt', sep='\t')

news_url_pattern = r'/\d{8}-'

news_urls = all_urls_df[all_urls_df['url'].str.contains(news_url_pattern, regex=True, na=False)]

print(news_urls)