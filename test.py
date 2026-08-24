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
        print(row)
        # skip NaN pages
        if row.page != row.page:
            print("Skipping null URL")
            continue
        snaps = None
        filename = "output/%s_timemap.txt" % row.id
        try:
            cache = open(filename, "r")
            print("Loading %s from cache" % row.id)
            content = cache.read()
            cache.close()
            snaps = process_timemap(row, content)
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
            os.makedirs("snapshots/%s" % snap["name"],exist_ok=True)
            date = snap["datetime"].strftime("%Y%m%d")
            print(snap["name"], date)
            photogs = f'snapshots/{snap["name"]}/{date}.html'
            try:
                print(snap["name"])
                print(date)
                pic = open(photogs, "r")
                pic.read()
                pic.close
            except FileNotFoundError:
                print("requesting")
                grab = requests.get(snap['url'])
                pic = open(photogs, "wb")
                pic.write(grab.content)
                pic.close()
                print("Sleeping for 6 seconds")
                sleep(6)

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
