# -*- coding: utf-8 -*-
"""
JSON to CSV tool for product IDs and URLs
@author: Ava McGee
"""
# Supress FutureWarnings raised by Pandas for read_json 
import warnings
warnings.simplefilter(action='ignore', category=FutureWarning)

# Import dependencies
import pandas as pd #Used to read JSONs and compile dataframes for export to CSV
import numpy as np #Pandas dependency
import datetime as dt 
from os import listdir 
from urllib.error import HTTPError

# Define starting variables
today = dt.date.today()
now = dt.datetime.today()
import_path = "import/"
import_df_list = []
final_df_list = []
import_dir = listdir(import_path)

# Open xlsx export files from the Import folder to retrieve product IDs
for file in import_dir:
    if file.endswith(".xlsx"):
        import_file = "{import_path}{file}".format(import_path=import_path, file=file)
        temp_df = pd.read_excel(import_file, usecols='D:D', dtype='str')
        import_df_list.append(temp_df)

# Combine product ID lists from all files and flatten into signle product ID list
import_df = pd.concat(import_df_list)
json_list = import_df.dropna().to_numpy().flatten()

# Iterate through each product ID in json_list to open JSONs as dataframes
for each_product in json_list:
    try:
        json_url = ('https://cdn.yourzoom.com/2m/{url}/{url}.yz/responsive-set.js'.format(url=each_product))
        df = pd.read_json(json_url, 'columns')
        dfs=df[["id","url"]]
        final_df_list.append(dfs)
        print("Product # {product} JSON read successfully!".format(product=each_product))
    except HTTPError:
        print("Error with product # {product}. See errors.txt".format(product=each_product))
        with open('errors.txt', 'a') as error_log:
            error_log.write("{now}: Product ID {url} did not return a valid JSON file. \n".format(now=now, url=each_product))

# Combine all JSON dataframes into a final dataframe and export to CSV
final_df = pd.concat(final_df_list)
final_df.to_csv('Export/json_url_export_{date}.csv'.format(date=today), index=False)
print("All JSON product IDs and URLs saves to /Export/json_url_export_{date}.csv".format(date=today))