import requests
import os
import re
import email.utils
import pandas as pd
import csv
import datetime
from time import sleep

def scrapey(source):
    table = pd.read_csv(source)
    #iterates through rows and returns value as nameduples. 
    for row in table.itertuples(index=False):
        print(row)
        # skip NaN pages
        if row.page != row.page:
            print("Skipping null URL")
            continue
        #don't understand why staps = num
        snaps = None
        #create a file named with id value of each row 
        filename = "output/%s_timemap.txt" % row.id
        #check if file already exists, put it through process_timemap() 
        try:
            cache = open(filename, "r")
            print("Loading %s from cache" % row.id)
            content = cache.read()
            cache.close()
            snaps = process_timemap(row, content)
        #if file doesn't exist, request records of snapshots from link in row.page
        except FileNotFoundError:
            print("Requesting ", row.page)
            r = requests.get("http://web.archive.org/web/timemap/link/%s" % row.page)
            cache = open(filename, "wb")
            cache.write(r.content)
            cache.close()
            snaps = process_timemap(row, r.content.decode())
            print("Sleeping between requests")
            sleep(10)
        for snap in snaps:
            #make a folder with name 'snapshots' and sub folder with name
            os.makedirs("snapshots/%s" % snap["name"],exist_ok=True)
            #convert datetime to string
            date = snap["datetime"].strftime("%Y%m%d")
            print(snap["name"], date)
            #I believe this is saying to create a file named date in the subfolder snap["name"]
            photogs = f'snapshots/{snap["name"]}/{date}.html'
            #check if file exists 
            try:
                print(snap["name"])
                print(date)
                pic = open(photogs, "r")
                pic.read()
                pic.close
            #if file does not exist, request the html for a specific snapshot
            except FileNotFoundError:
                print("requesting")
                grab = requests.get(snap['url'])
                pic = open(photogs, "wb")
                #write cotnent of requested html into the new file. 
                pic.write(grab.content)
                pic.close()
                print("Sleeping for 500 seconds")
                sleep(500)

       


def process_timemap(school, timemap):
    snapshots = []
    shoots = []
    #split lines at html linebreak
    lines = timemap.split(",\n")
    #iterate through the lines 
    for line in lines:
        print(line)
        # the URL is always first, followed by a list of attrib="value" pairs, separated by ;
        # so split the line to isolate pairs 
        url, *attribs = line.split("; ")
        # trim the angle brackets off the URL
        #I believe this line takes away the extra characters
        url = re.sub(r"^<|>$", "", url)
        #unclear what the line beneath this does. 
        #I believe it breaks the line apart and so that "url" and "name" become headers
        row = { "url": url, "name": school.name }
        # for each attribute pair, split it and add its key/value to the row object (unclear what this means)
        for attrib in attribs:
            key, value = attrib.split("=")
            row[key] = re.sub(r"^\"|\"$", "", value).strip()
        # if the row is not a memento, skip it
        if row.get("rel") is None or "memento" not in row["rel"]:
            continue
        # convert the date into a Python datetime object
        if "datetime" in row:
            row["datetime"] = email.utils.parsedate_to_datetime(row["datetime"])
        snapshots.append(row)
    #from here down I start to become very generally confused. 
    if len(snapshots) == 0:
        return []
    snapshots.sort(key = lambda row: row["datetime"] )
    current = snapshots[0]
    shoots = [ current ]
    for row in snapshots:
        currentDate = current['datetime']
        date = row['datetime']
        if date.month != currentDate.month or date.year != currentDate.year:
            shoots.append(row)
            current = row
        else:
            continue
    return shoots

scrapey("IndySchool.csv")
