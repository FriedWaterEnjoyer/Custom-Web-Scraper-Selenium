#//// Imports ////#


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec



#//// Constant ////#


ALL_URLS = [

    "https://www.amazon.com/",

]


#//// Webdriver Setup + Log-in ////#


da_options = webdriver.ChromeOptions()

da_options.add_experimental_option("detach", True)

da_webdriver = webdriver.Chrome(options=da_options) # Creating a webdriver object.

da_webdriver.get(ALL_URLS[0])


#//// Captcha-pass ////#


cont_button = WebDriverWait(da_webdriver, 20).until(ec.presence_of_element_located((By.XPATH, "/html/body/div/div[1]/div[3]/div/div/form/div/div/span/span/button")))

# Waiting for the button to be located. (I.e., waiting for the page to load).

cont_button.click() # Clicking the "cont_button" only after the aforesaid condition is satisfied.


#//// Main Page + Entry Search ////#


da_search = "Tails The Fox Plushie" # Defining a search entry. (My cute boy :3)

da_entry = WebDriverWait(da_webdriver, 30).until(ec.presence_of_element_located((By.XPATH, '//*[@id="twotabsearchtextbox"]')))

# Same thing as with the cont_button, only now it's an entry.

da_entry.send_keys(da_search) # Typing the search request after the entry has been found.

da_entry.send_keys(Keys.ENTER) # Making selenium press an Enter key after the entry field has been filled.


#//// Clicking the correct button ////#


da_correct_item = WebDriverWait(da_webdriver, 30).until(ec.presence_of_element_located((By.XPATH, '/html/body/div[1]/div[1]/div[1]/div[1]/div/span[1]/div[1]/div[4]/div/div/span/div/div/div[3]/div[1]/a')))

da_correct_item.click()

# Yuipeeeee :D
