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
    - pandas: Install [here](https://pandas.pydata.org/docs/getting_started/install.html)  
    - requests: Install [here](https://pypi.org/project/requests/)

## Schema 
This application expects users to have a csv file  which will be input to scrapey(). The sheet should have the following headers.
- id
- school
- name
