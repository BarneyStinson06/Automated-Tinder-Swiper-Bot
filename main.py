from sys import executable
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep


options = Options()
service=Service("E:\\chromefile\\chromedriver-win64\\chromedriver.exe")

options.add_experimental_option("debuggerAddress","localhost:8988")
driver=webdriver.Chrome(service=service,options=options)
# driver.maximize_window()

driver.get("https://tinder.com/app/recs")
failure_count=0
wait =  WebDriverWait(driver, 15)

previous_profile=""
while True:
    namee = wait.until(EC.presence_of_element_located((By.XPATH, "//span[@itemprop='name']")))
    name=namee.text
    try:
        age= driver.find_element(By.XPATH,"//span[@itemprop='age']").text
        current_profile = name + " " + age
    except:
        current_profile = name
    if current_profile!=previous_profile:

        sleep(3)
        like_btn = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//span[normalize-space()='Like']/ancestor::button")
            )
        )
        driver.execute_script("arguments[0].click();", like_btn)
        previous_profile=current_profile
        # close_buttons = driver.find_elements(By.XPATH, "//button[contains(@class='close')]")
        # print(close_buttons)
    else:
        failure_count+=1
        if failure_count==1:
            sleep(3)
            like_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//span[normalize-space()='Like']/ancestor::button")
                )
            )
            driver.execute_script("arguments[0].click();", like_btn)
            previous_profile = current_profile

        elif failure_count==2:
            quit()
