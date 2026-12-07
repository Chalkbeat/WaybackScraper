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
    #iterates through rows and returns value as named tuples. 
    for row in table.itertuples(index=False):
        print(row)
        # skip NaN pages. If page does not equal itself then it's NaN.  
        if row.page != row.page:
            print("Skipping null URL")
            continue
        #None initializes snaps, which will eventually contain a list extracted from timemaps. It will exist for the rest of this loop. 
        snaps = None
        #create a file name with id value of each row 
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
        # Iterates through the entries found in timemap(). Here snaps are all the snapshots that the Internet archive has saved on that page. 
        for snap in snaps:
            #make a folder with name 'snapshots' and sub folder with name
            os.makedirs("snapshots/%s" % snap["name"],exist_ok=True)
            #convert datetime to string with most significant portions first. In this instance, that's year, month, day. 
            date = snap["datetime"].strftime("%Y%m%d")
            print(snap["name"], date)
            # create a file name with date in the subfolder snap["name"]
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
                #write cotnent of requested html into the new file to the same file name we created. 
                pic.write(grab.content)
                pic.close()
                print("Sleeping for 500 seconds")
                sleep(500)

       

def process_timemap(school, timemap):
    snapshots = []
    shoots = []
    #split lines at line break
    lines = timemap.split(",\n")
    #iterate through the lines 
    for line in lines:
        print(line)
        # the URL is always first, followed by a list of attrib="value" pairs, separated by ;
        # so split the line to isolate pairs, first url and then everything else becomes an array known as attribs. 
        url, *attribs = line.split("; ")
        # trim the angle brackets off the URL
        #Removes starting and ending angle brackets from the line. 
        url = re.sub(r"^<|>$", "", url)
        #Create a dictionary with keys, url variable as value and name has school name passed into function. Name come from csv and url comes from each line of the timemap file.
        row = { "url": url, "name": school.name }
        # for each attribute pair, split it on the =, get rid of quotes around the value, and store that in the dictionary alongside url and name. 
        for attrib in attribs:
            #go through each attrib array. First value in array becomes key, second becomes value 
            key, value = attrib.split("=")
            #adding to the dictionary and stripping quotes from the value. 
            row[key] = re.sub(r"^\"|\"$", "", value).strip()
        # if the row is not a memento, skip it
        if row.get("rel") is None or "memento" not in row["rel"]:
            continue
        # convert the date into a Python datetime object, which are standardized. 
        if "datetime" in row:
            row["datetime"] = email.utils.parsedate_to_datetime(row["datetime"])
        #add each row to snapshots. 
        snapshots.append(row)
    #if we didn't get snapshots return an empty array. 
    if len(snapshots) == 0:
        return []
    #Sort lets us say "when I compare an object what should I use to sort it." Lambda says for each row, use date for sorting. By default sorts newest to oldest. 
    snapshots.sort(key = lambda row: row["datetime"] )
    #Because it's sorted newest to oldest, the first snapshot (aka snapshots[0]) is latest. 
    current = snapshots[0]
    #Shoots is a new array that contains current as its first item. 
    shoots = [ current ]
    #For each item for all the snapshots in the timemap, loop through those. Compare the date of the snapshot on the timemap against the current date. 
    for row in snapshots:
        currentDate = current['datetime']
        date = row['datetime']
        #Paring down to one per month by checking if month or year is the same as current. 
        if date.month != currentDate.month or date.year != currentDate.year:
            #If new snapshots are in different month and year add it to shoots array. 
            shoots.append(row)
            #change current to the snapshot we just processed. 
            current = row
        else:
            continue
    # Shoots, an array of unique per month webiste captured meta data becomes the value assigned to snaps in first function. 
    return shoots

scrapey("IndySchool.csv")
