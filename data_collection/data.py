import time
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
project_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
download_path = os.path.join(project_path, "bronze", "dwnld")
os.makedirs(download_path, exist_ok=True)
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("prefs",
    {
        "download.default_directory": download_path,
        "download.prompt_for_download": False
    }
)
driver = webdriver.Chrome(options=chrome_options)

URL = "https://cricsheet.org/downloads/"
driver.get(URL)
time.sleep(5)

ipl_json = driver.find_element(By.XPATH, '//*[@id="main"]/div/table[3]/tbody/tr[14]/td[4]/ul/li[1]/a')
ipl_json.click()
