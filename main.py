

import pandas as pd

rewards_df = pd.read_csv('RewardsData.csv')

# print(rewards_df.head(20))

# print(rewards_df.isna().sum())



# print(rewards_df.isna())
# missing_value_count = rewards_df.isna().sum()

# print(missing_value_count)

# create and display missing value percentage variable
# missing_value_percentage = missing_value_count / len(rewards_df) * 100

# print(missing_value_percentage)

# Convert the 'Last Seen' column from a generic object to datetime

# check_last_seen = rewards_df['Last Seen']




# check_last_seen = pd.to_datetime(rewards_df['Last Seen'])



# print(check_last_seen)

# max and min value
# max_check = check_last_seen.max()
# min_check = check_last_seen.min()

# print(max_check)
# print(min_check)

# get a count of the total number of missing values 
# rewards_df['Last Seen'].min()

# rewards_df['Last Seen'].fillna(value=rewards_df['Last Seen'].min(), inplace=True)
# missing_value_counts = rewards_df.isna().sum()
# print(missing_value_counts)


# Removing records that contain missing values and assign result to newdateframe
reward_df_sample = rewards_df.dropna()
# print(reward_df_sample)


#  To confirm missing values that are dropped
missing_value_count = reward_df_sample.isna().sum()
# print(missing_value_count)


#  Remove a column
# reward_df_sample = reward_df_sample.drop(columns='Tags')
# print(reward_df_sample)

# Drop the 'Tags' column from reward_df_sample
# reward_df_sample = reward_df_sample.drop(columns='Tags')
# print(reward_df_sample)

# get a list of unique values for all city column
# city_unique_values = sorted(reward_df_sample['City'].unique())
# # print(city_unique_values)

# city_unique_values.sort()
# print(city_unique_values)



# replace with varaitions of Wiston Salem with the correct format
reward_df_sample['City'].replace(to_replace=['Winston Salem', 'Winston Salem ', 'Winston salem', 'Winston salem ', 'Winston-Salem', 'Winston-Salem ', 'Winston-Salem, NC', 'Winston-salem'], value='Wiston-Salem', inplace=True)

# remove all leding and trailing spaces from the city column
reward_df_sample['City'] = reward_df_sample['City'].str.strip()


# fix any casing issues present in city list
reward_df_sample['City'] = reward_df_sample['City'].str.title()


# get a list of unique values for all city column
# city_unique_values = sorted(reward_df_sample['City'].unique())
# print(city_unique_values)

# city_unique_values.sort()
# print(city_unique_values)


# get a list of uniques values for all zip column
# zip_uniques_values = sorted(reward_df_sample['Zip'].unique())
# print(zip_uniques_values)

# zip_uniques_values.sort()
# print(zip_uniques_values)


# truncate all zip codes with more than  five-digits down to five
reward_df_sample['Zip'] = reward_df_sample['Zip'].str[:5]

# create a boolen index to check for zip cods with a length of five digits
zip_codes_boolean_index = reward_df_sample['Zip'].str.len() == 5

# display result of boolean index 
# print(zip_codes_boolean_index)

# drop records that have a zip code not equal to five 
reward_df_sample = reward_df_sample[zip_codes_boolean_index]


# get list of unique values for zip column 
zip_uniques_values = sorted(reward_df_sample['Zip'].unique())
print(zip_uniques_values)

zip_uniques_values.sort()
print(zip_uniques_values)

