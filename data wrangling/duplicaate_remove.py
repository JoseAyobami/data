import pandas as pd


reward_df_sample = pd.read_csv('WrangledRewardsData2.csv')
# print(reward_df_sample)

# check for duplicates
duplicates = reward_df_sample.duplicated()
# print(duplicates)

# get the count of duplicate records
# print(duplicates.sum())

# remove duplicates
rewards_df_clean = reward_df_sample.drop_duplicates()

# confirm duplicates have been removed
duplicates = rewards_df_clean.duplicated()
# print(duplicates.sum())

# export dataframe to csv file
rewards_df_clean.to_csv("CleanedRewardsData.csv")
