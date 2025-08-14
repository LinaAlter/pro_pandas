import pandas as pd


visit_log_df = pd.read_csv('source/visit_log.csv', sep=';')

visit_log_df['source_type'] = visit_log_df['traffic_source']

visit_log_df.loc[visit_log_df['traffic_source'].isin(['yandex', 'google']), 'source_type'] = 'organic'

visit_log_df.loc[visit_log_df['traffic_source'].isin(['paid', 'email']) & (visit_log_df['region'] == 'Russia'), 'source_type'] = 'ad'

visit_log_df.loc[visit_log_df['traffic_source'].isin(['paid', 'email']) & (visit_log_df['region'] != 'Russia'), 'source_type'] = 'other'

print(visit_log_df[['traffic_source', 'region', 'source_type']].head(10))