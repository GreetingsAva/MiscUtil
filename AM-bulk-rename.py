# -*- coding: utf-8 -*-
"""
Bulk download tool that uses csv to download images and rename them
"""

import csv
import urllib.request
res = []

with open('ids.csv', encoding='utf8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        fileurl = row['img_path']
        filename = row['rename_img']
        res.append(urllib.request.urlretrieve(fileurl, filename))