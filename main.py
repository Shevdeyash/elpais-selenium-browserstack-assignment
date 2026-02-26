from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import requests
import string

# ---------------------------------
# PUT YOUR CREDENTIALS HERE
# ---------------------------------

USERNAME = "yashshevde_Op2mN9"
ACCESS_KEY = "uxtAyrfJqGoypQzqF8X3"

BROWSERSTACK_URL = f"https://{USERNAME}:{ACCESS_KEY}@hub-cloud.browserstack.com/wd/hub"

# ---------------------------------
# Define 5 environments
# ---------------------------------

platforms = [
    {
        "browserName": "Chrome",
        "browserVersion": "latest",
        "os": "Windows",
        "osVersion": "10",
        "name": "Windows 10 - Chrome"
    },
    {
        "browserName": "Firefox",
        "browserVersion": "latest",
        "os": "Windows",
        "osVersion": "11",
        "name": "Windows 11 - Firefox"
    },
    {
        "browserName": "Safari",
        "browserVersion": "latest",
        "os": "OS X",
        "osVersion": "Monterey",
        "name": "Mac - Safari"
    },
    {
        "deviceName": "iPhone 13",
        "realMobile": "true",
        "osVersion": "15",
        "name": "iPhone 13"
    },
    {
        "deviceName": "Samsung Galaxy S22",
        "realMobile": "true",
        "osVersion": "12.0",
        "name": "Samsung Galaxy S22"
    }
]

# ---------------------------------
# Run test for each platform
# ---------------------------------

for caps in platforms:

    print("\nRunning on:", caps["name"])

    options = Options()

    # Add BrowserStack capabilities
    options.set_capability("browserName", caps.get("browserName"))
    options.set_capability("browserVersion", caps.get("browserVersion"))

    if "os" in caps:
        options.set_capability("bstack:options", {
            "os": caps.get("os"),
            "osVersion": caps.get("osVersion"),
            "sessionName": caps.get("name")
        })

    if "deviceName" in caps:
        options.set_capability("bstack:options", {
            "deviceName": caps.get("deviceName"),
            "osVersion": caps.get("osVersion"),
            "realMobile": caps.get("realMobile"),
            "sessionName": caps.get("name")
        })

    driver = webdriver.Remote(
        command_executor=BROWSERSTACK_URL,
        options=options
    )

    driver.get("https://elpais.com/opinion/")
    time.sleep(3)

    articles = driver.find_elements(By.CSS_SELECTOR, "article a")
    links = []

    for article in articles:
        link = article.get_attribute("href")

        if link and "/opinion/" in link and "/20" in link:
            links.append(link)

        if len(links) == 5:
            break

    spanish_titles = []

    for link in links:
        driver.get(link)
        time.sleep(2)

        try:
            title = driver.find_element(By.TAG_NAME, "h1").text.strip()

            if title == "":
                continue

            spanish_titles.append(title)

        except:
            continue

    print("Collected Titles:")
    for t in spanish_titles:
        print("-", t)

    # -------------------------
    # Translation
    # -------------------------

    translated_titles = []

    for title in spanish_titles:
        try:
            url = "https://translate.googleapis.com/translate_a/single"
            params = {
                "client": "gtx",
                "sl": "es",
                "tl": "en",
                "dt": "t",
                "q": title
            }

            response = requests.get(url, params=params)
            result = response.json()

            translated_text = result[0][0][0]
            translated_titles.append(translated_text)

        except:
            continue

    print("\nTranslated Titles:")
    for t in translated_titles:
        print("-", t)

    # -------------------------
    # Word Frequency Analysis
    # -------------------------

    all_text = " ".join(translated_titles).lower()
    all_text = all_text.translate(str.maketrans("", "", string.punctuation))
    words = all_text.split()

    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    print("\nRepeated Words (>2 times):")

    found = False
    for word, count in word_count.items():
        if count > 2:
            print(word, ":", count)
            found = True

    if not found:
        print("No words repeated more than 2 times.")

    driver.quit()

print("\nAll BrowserStack executions completed.")