# El País Opinion Scraper – Selenium + BrowserStack

This project demonstrates:

- Web scraping using Selenium
- Translation using HTTP API
- Word frequency analysis
- Cross-browser testing using BrowserStack

## Features

1. Opens El País Spanish website
2. Navigates to Opinion section
3. Extracts first 5 article titles
4. Translates titles to English
5. Performs word frequency analysis
6. Runs on multiple browsers via BrowserStack

## Technologies

- Python
- Selenium
- Requests
- BrowserStack Automate

## Setup

1. Create virtual environment
   python -m venv venv
   venv\Scripts\activate

2. Install dependencies
   pip install -r requirements.txt

3. Add BrowserStack credentials inside main.py

4. Run
   python main.py