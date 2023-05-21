#!/usr/bin/python

import manpa
from selenium.webdriver.common.by import By

mp = manpa.Manpa(isDebug=True)
with mp.open_selenium_client() as driver:
    driver.get_and_wait("https://kernel.org")
    atag = driver.find_elements(By.XPATH, value="//a[text()='tarball']")[0]
    url, filename = driver.click_for_download_information_or_downloaded_file(atag)
    print(url, filename)
