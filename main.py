import multiprocessing

import pandas as pd
import numpy as np
import random
import time
from datetime import datetime
from tqdm import tqdm
from multiprocessing import Pool
# 1. Reading data in chunks
# Initialize an empty list to store the chunks
private_rooms = []
listings = pd.read_csv('data/listings.csv')
# Read the CSV file in chunks This approach allows you to process data incrementally, reducing memory usage and potentially speeding up your workflow.
for chunk in pd.read_csv('data/listings.csv', chunksize=1000):
    # Process each chunk (for example, filter listings where room_type is "Private room")
    processed_chunk = chunk[chunk["room_type"] == "Private room"]

    # Append the processed chunk to the list
    private_rooms.append(processed_chunk)

# Combine all processed chunks into a dataframe
private_rooms = pd.concat(private_rooms)
print("Private Rooms DataFrame:")
print(private_rooms.head())

# 2. Render a progress bar while using the apply() function

tqdm.pandas()  # add this to integrate progress bar functionality to pandas


def convert_to_datetime(date):
    # return date if type of date is not string
    if type(date) != str:
        return date

    # time.sleep() added to demonstrate the progress bar more effectively
    time.sleep(0.001)

    # returns a datetime object
    return datetime.strptime(date, "%Y-%m-%d")
# Apply the function to the "last_review" column with a progress bar progress_apply(). This will automatically render a progress bar
private_rooms["last_review"] = private_rooms["last_review"].progress_apply(convert_to_datetime)
print("\nPrivate Rooms with Converted 'last_review' Column:")
print(private_rooms.head())

# 3. Effortlessly Populate Multiple Columns in Pandas Using apply() with result_type="expand"

def get_date_and_month_name(last_review_date):
    # returns the day and month
    return last_review_date.day_name(), last_review_date.month_name()


private_rooms[["Day", "Month"]] = private_rooms.apply(
    lambda x : get_date_and_month_name(x["last_review"]),
    axis=1,
    result_type="expand"
)
print("\nPrivate Rooms with 'Day' and 'Month' Columns:")
print(private_rooms.head())

# 4. Perform Complex Merging with merge() and indicator=True
reviews = pd.read_csv("data/reviews.csv")
merged_df = listings.merge(
    reviews,
    left_on="id",
    right_on="listing_id",
    how="outer",
    indicator=True
)
print("\nMerged DataFrame:")
print(merged_df.head())

# 5. Segmenting Data into Price Brackets Using pd.cut()
# Create bins and label for each bin
bins = [0, 100, 250, 500, 1000, float('inf')]
labels = ["$0 - $100", "$101 - $250", "$251 - $500", "$500 - $1000", "$1000+"]

listings["price_bucket"] = pd.cut(listings["price"], bins=bins, labels=labels)
print("\nListings with 'price_bucket' Column:")
print(listings.head())
#6. Cross-Tabulation Analysis of Prices and Room Types
# Function to compute crosstab for a chunk of data
room_type_breakup = pd.crosstab(
    listings["price_bucket"],
    listings["room_type"],
    margins=True  # This will add the row and column totals
)
print("\nRoom Type Breakup Crosstab:")
print(room_type_breakup)
