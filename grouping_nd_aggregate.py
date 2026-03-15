import pandas as pd


rewards_df_clean = pd.read_csv('CleanRewardsData.csv')

# Create DataFrame from RewardsData CSV

# print(rewards_df_clean)


# group records by state name
state_groups = rewards_df_clean.groupby('State Name')
# print(state_groups)

# # output the sum aggregation values for numeric columns
state_groups.sum()

# output multiple aggregation values for 'Points Spent' Column
state_groups['Points Spent'].agg(['count', 'sum', 'mean', 'max', 'min'])
print(state_groups['Points Spent'].agg(['count', 'sum', 'mean', 'max', 'min']))