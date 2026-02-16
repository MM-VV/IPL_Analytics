import bs4 as bs                       
import urllib.request               
import csv
#all required libraries are imported

source = urllib.request.urlopen('https://www.iplt20.com/stats/2018').read()
#requests to open the specified URL, reads it which is assigned to an object
soup = bs.BeautifulSoup(source, 'lxml')
#BeautifulSoup object is created with lxml parser

f = csv.writer(open('H:\\new.csv', 'w'))
#opens a csv file in the specified location to write the scraped data
f.writerow(['No', 'Team', 'Played', 'Won', 'Lost', 'Tied', 'N/R', 'Net RR', 'For', 'Against', 'Pts', 'Form'])
#writes the header for the data

table_rows = soup.find_all('tr')
#finds all the tables rows in the HTML code
for tr in table_rows:
#for all the rows in the table, the below block of code is repeated
    td = tr.find_all('td')
    #table data inside the rows are captured
    rows = [i.text for i in td]
    #returns the text format of the table data which is assigned to rows
    print(rows)
    #prints the rows 
    f.writerows([rows])
    #writes the scraped data to the csv file created

