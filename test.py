import requests
import os
import re
import email.utils
import pandas as pd
import csv

df='test.csv'

def scrapey():
  urls = pd.read_csv(df)
  for row in urls.itertuples(index=False):
      filename="output/"+row.id+"_timemap.txt"
      try:
        cache=open(filename,"r")
        content = cache.read() 
        cache.close()
        process_timemap(row,r.content.decode())
        #os.stat(filename)
        #if it does exist we want to read it and probably call process timestamp with its contents 
        continue
      except:
         r=requests.get("http://web.archive.org/web/timemap/link/%s" % row.page)
         pass
      r=requests.get("http://web.archive.org/web/timemap/link/%s" % row.page)
      #print(r.content)
      cache = open(filename,"wb")
      cache.write(r.content)
      cache.close()
      process_timemap(filename,row,r.content.decode())
      #break

def process_timemap(filename,school,timemap):

  with open(filename) as f:
    stuff = f.read()
    print(stuff)
  # split it on commas followed by newlines
  # not sure why each line ends with a comma, that's dumb
  #lines = stuff.split(",\n")
  for line in stuff:
    # the URL is always first, followed by a list of attrib="value" pairs, separated by ;
    # so split the line
    (url, *attribs) = line.split("; ")
    # trim the angle brackets off the URL
    url = re.sub(r"^<|>$", "", url)
    row = { "url": url }
    # for each attribute pair, split it and add its key/value to the row object
    for attrib in attribs:
      (key, value) = attrib.split("=")
      row[key] = re.sub(r"^\"|\"$", "", value).strip()
    # convert the date into a Python datetime object
    if "datetime" in row:
      row["datetime"] = email.utils.parsedate_to_datetime(row["datetime"])

    # can we print our variables to understand how they're formatted and what we actually want to save?
    # save all of our variables somehow

scrapey()
  
#with open("IndySchool.csv", newline='') as file:
  #reader = csv.DictReader(file)
  #print(reader)
  #for row in reader.itertuples(index=False):
    #print(row["Page"]) 
#There needs to be a for loop so each item in the url list becomes the variable for requests.get().
#I'm not totally sure about the order of operations (outside or inside function)
#def scrapey():
# open csv list or interact with CSV loop in some way to get the URL and reformat it for Memento specs
# need to use string/concatenation to combine API base with raw URL coming from spreadsheet
# r=requests.get("http://web.archive.org/web/timemap/link/%s" % urls)
# FOR ME: regex for link: [a-z]+[:.].*?(?=>)
# FOR ME: regex for date: (?<=\bdatetime\b=")[A-Z]+[a-z]+[,]+\s+\d+\s+[A-Z]+[a-z]+\s+\d+\s+\d+[:]\d+[:]\d+\s[A-Z]+
#would do a print function here just to check

## FOR SOPHIE TO EDIT!!!!
# check for folder name/existence
# somehow we need to get the folder name from the CSV
# save file out to folder with timemap

#with open r.data as f:
   #content = r.data()
  # split it on commas followed by newlines
#lines = content.split(",\n")
#for line in lines:
    # the URL is always first, followed by a list of attrib="value" pairs, separated by ;
    # so split the line
    #(url, *attribs) = line.split("; ")
    # trim the angle brackets off the URL
    #url = re.sub(r"^<|>$", "", url)
    #row = { "url": url }
    # for each attribute pair, split it and add its key/value to the row object
    #for attrib in attribs:
    #(key, value) = attrib.split("=")
    #row[key] = re.sub(r"^\"|\"$", "", value).strip()
    # convert the date into a Python datetime object
    #if "datetime" in row:
      #row["datetime"] = email.utils.parsedate_to_datetime(row["datetime"])
      #print(row)
    #I would make a nested dictionary of url and datetime pairs 
#print(nested_dictionary)
#Here is a little fuzzy: I was thinking about converting the datetime to a timestamp and inserting it in the wayback memento url and along with the link
#Is the above line crazy ??? if not I would do the conversion within the dictionary 
# create another requests.get pull that uses the memento link but this time pulls the variables from the dictionary in 
#I'm thinking this could prehaps be its own seperate function and later on we can integrate into one big function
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