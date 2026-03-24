from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import time
import csv

options = Options()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("user-agent=Mozilla/5.0")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

driver.get("https://www.naukri.com/software-developer-jobs")

time.sleep(5)

# Scroll
for i in range(3):
    driver.execute_script("window.scrollBy(0, 500);")
    time.sleep(2)

jobs = driver.find_elements("css selector", "div.cust-job-tuple")

print("Jobs found:", len(jobs))

# CSV
with open("jobs.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Company", "Location"])

    for job in jobs:
        try:
            title = job.find_element("css selector", "a.title").text
        except:
            title = "N/A"

        try:
            company = job.find_element("css selector", "a.comp-name").text
        except:
            company = "N/A"

        try:
            location = job.find_element("css selector", ".locWdth").text
        except:
            location = "N/A"

        print(title, "|", company, "|", location)

        writer.writerow([title, company, location])

driver.quit()