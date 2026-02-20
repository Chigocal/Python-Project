from selenium import webdriver
from selenium.webdriver.common.by import By

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

try:
    driver.get("https://python.org")
    
    # Locate the parent <ul> container
    data_list = driver.find_element(By.CSS_SELECTOR, value=".event-widget ul")

    # Get all the <li> elements
    items = data_list.find_elements(By.TAG_NAME, value="li")

    # Create a list to store our dictionaries
    events_data = []

    for item in items:
        # Create a dictionary with specific key names for each row
        event_dict = {
            "date": item.find_element(By.TAG_NAME, "time").text,
            "name": item.find_element(By.TAG_NAME, "a").text
        }
        # Add this dictionary to our list
        events_data.append(event_dict)

    # Print the result
    print(events_data)

except Exception as e:
    print(f"Error: {e}")

finally:
    driver.quit()