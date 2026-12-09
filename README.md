# Wayback Scraper

## About
 This project contains a scraper for the [WayBack Machine](http://web.archive.org/), a project of the Internet Archive, where users can save snapshots of websites. The scraper allows users to request snapshots of a series of websites over time and compile seperate .html files for each snapshot of the site.  

 It was built by the data team at Civic News Company in 2026. 
    - Thomas Wilburn, Senior Data Editor
    - Kae Petrin, Data & Graphics Reporter
    - Sophie Hayssen, Revson Data Fellow 

## Installations 
To use the scraper clone the repository in your code editor by either trhough the Github website or by running 'git clone <repository-url>' in your command line. 

This scraper is coded in Python, which you can download [here](https://www.python.org/downloads/) if you have not already. 

It also uses the following libraries: 
- pandas | Install [here](https://pandas.pydata.org/docs/getting_started/install.html)  
- requests | Install [here](https://pypi.org/project/requests/)

## Schema 
This application expects users to have a csv file which will be input to scrapey(). This is the file the scraper will scan for links to make requests. The sheet should have the following headers.
- id
- school
- name
- page (contains link to page)

If you run the program you will get the following folders:
| Folder| description|
| --- | ---|
| output | a record of all snapshots of the links under the page column in the original csv file with all attributes. Files are named based off of the id column. |
| snapshots | contains folders using the 'name' column in the original csv, inside folder files with the html from each snapshot. Those files are named based on the date the snapshot was taken in the following convention: YYYYMMDD|
