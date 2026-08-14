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
    for row in table.itertuples(index=False):
        filename = "output/" + row.id + "_timemap.txt"
        snaps = None
        try:
            cache = open(filename, "r")
            content = cache.read()
            cache.close()
            snaps = process_timemap(row, content)
            print(snaps)
            print(row.id)
        except FileNotFoundError:
            r = requests.get("http://web.archive.org/web/timemap/link/%s" % row.page)
            cache = open(filename, "wb")
            cache.write(r.content)
            cache.close()
            snaps = process_timemap(row, r.content.decode())
            print("Sleeping for 5 seconds")
            sleep(5)
    for snap in snaps:
        os.makedirs("snapshots/%s" % snap["name"],exist_ok=True)
        date = snap["datetime"].strftime("%Y%m%d")
        print(snap["name"])
        #try:
           # pic = open(f'{snap["name"]}/{date}.html', "r")
           # pic.read()
            #pic.close
        #except FileNotFoundError:
            #grab = requests.get(snap['url'])
            #pic = open(f'{snap["name"]}/{date}.html', "wb")
            #pic.write(grab.content)
            #pic.close()
            #print("Sleeping for 6 seconds")
            #sleep(6)
        
        #make the request 
        #write request content to pic
        #close pic reference 
      
        #shots = pd.DataFrame(snaps)
        #shots.to_csv("csv/" + row.id + "_snapshots.csv")
        # use os.makedirs() to create a folder for school
        # run through the snaps array and request each item, then save into that folder as YYYYMMDD.html


def process_timemap(school, timemap):
    snapshots = []
    shoots = []
    lines = timemap.split(",\n")
    for line in lines:
        # the URL is always first, followed by a list of attrib="value" pairs, separated by ;
        # so split the line
        url, *attribs = line.split("; ")
        # trim the angle brackets off the URL
        url = re.sub(r"^<|>$", "", url)
        row = { "url": url, "name": school.name }
        # for each attribute pair, split it and add its key/value to the row object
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
        #I've created a basic filter but I want to create a more dynamic filter that pulls one snapshot per year. 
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
   
    
           

                
                  
              
             
    
      

    # todo: filter or cull snapshots so it's not grabbing an unmanageable number
    # todo: call a new function to grab each snapshot and save them
    # can we print our variables to understand how they're formatted and what we actually want to save?
    # save all of our variables somehow
#def scrapeytoo():
    #for file in output:

scrapey("IndySchool.csv")

# with open("IndySchool.csv", newline='') as file:
# reader = csv.DictReader(file)
# print(reader)
# for row in reader.itertuples(index=False):
# print(row["Page"])
# There needs to be a for loop so each item in the url list becomes the variable for requests.get().
# I'm not totally sure about the order of operations (outside or inside function)
# def scrapey():
# open csv list or interact with CSV loop in some way to get the URL and reformat it for Memento specs
# need to use string/concatenation to combine API base with raw URL coming from spreadsheet
# r=requests.get("http://web.archive.org/web/timemap/link/%s" % urls)
# FOR ME: regex for link: [a-z]+[:.].*?(?=>)
# FOR ME: regex for date: (?<=\bdatetime\b=")[A-Z]+[a-z]+[,]+\s+\d+\s+[A-Z]+[a-z]+\s+\d+\s+\d+[:]\d+[:]\d+\s[A-Z]+
# would do a print function here just to check

## FOR SOPHIE TO EDIT!!!!
# check for folder name/existence
# somehow we need to get the folder name from the CSV
# save file out to folder with timemap

# with open r.data as f:
# content = r.data()
# split it on commas followed by newlines
# lines = content.split(",\n")
# for line in lines:
# the URL is always first, followed by a list of attrib="value" pairs, separated by ;
# so split the line
# (url, *attribs) = line.split("; ")
# trim the angle brackets off the URL
# url = re.sub(r"^<|>$", "", url)
# row = { "url": url }
# for each attribute pair, split it and add its key/value to the row object
# for attrib in attribs:
# (key, value) = attrib.split("=")
# row[key] = re.sub(r"^\"|\"$", "", value).strip()
# convert the date into a Python datetime object
# if "datetime" in row:
# row["datetime"] = email.utils.parsedate_to_datetime(row["datetime"])
# print(row)
# I would make a nested dictionary of url and datetime pairs
# print(nested_dictionary)
# Here is a little fuzzy: I was thinking about converting the datetime to a timestamp and inserting it in the wayback memento url and along with the link
# Is the above line crazy ??? if not I would do the conversion within the dictionary
# create another requests.get pull that uses the memento link but this time pulls the variables from the dictionary in
# I'm thinking this could prehaps be its own seperate function and later on we can integrate into one big function
#

## FOR SOPHIE TO EDIT!!!!
# second scraper that uses the timemap URLs to pull and save snapshots to files
# this uses a different version of the requests code that we built in the "test" file we were in previously w/ the vanilla Wayback API
# use e.g. "http://web.archive.org/web/20060101064348/http://www.example.com:80/" just go to this and scrape/save
# we need to add a way to "check" for existence of specific timestamp/snapshot already within each folder
# save file out to folder with timemap

# for each line, check for URL and datetime plain text
# save each URL and datetime= to csv
# repeat
# identify relevant snapshots??? somehow???
