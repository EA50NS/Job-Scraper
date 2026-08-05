import csv
from asyncio import wait
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import requests
from bs4 import BeautifulSoup


def get_url_BC(pos, loc):
    #template = 'https://www.workbc.ca/find-job/search-jobs#/job-search;search={};city={};'
    template = 'https://tre.tbe.taleo.net/tre01/ats/careers/v2/searchResults?org=CITYBURNABY&cws=37'
    url = template.format(pos, loc)
    return url

def get_url_ON(pos, loc):
    template = ''
    url = template.format(pos, loc)
    return url


def webdriver_get(url):
    driver = webdriver.Chrome()
    driver.get(url)

    last_height = driver.execute_script("return document.body.scrollHeight")
    while True:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)  # wait for new content to load — adjust as needed

        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height

    html = driver.page_source
    return html


def scrape_url(url):
    response = requests.get(url)
    print(response.url)
    print(response.status_code)

    soup = BeautifulSoup(response.content, 'html.parser')
    cards = soup.find_all('div', class_="oracletaleocwsv2-accordion oracletaleocwsv2-accordion-expandable clearfix")
    #titles = soup.find_all('div', class_="ng-star-inserted")

    print("found jobs: ", len(cards))
    #print("found titles: ", len(titles))


def scrape_html(html):
    soup = BeautifulSoup(html, 'html.parser')
    cards = soup.find_all('div', class_="oracletaleocwsv2-accordion oracletaleocwsv2-accordion-expandable clearfix")
    titles = soup.find_all('h4', class_="oracletaleocwsv2-head-title")

    print("found jobs:", len(cards))
    print("found titles:", len(titles))

if __name__ == '__main__':
    scrape_html(webdriver_get('https://tre.tbe.taleo.net/tre01/ats/careers/v2/searchResults?org=CITYBURNABY&cws=37'))