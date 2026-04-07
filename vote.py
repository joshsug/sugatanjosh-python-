from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from concurrent.futures import ThreadPoolExecutor
import threading

# Path to Geckodriver executable
geckodriver_path = r"C:\Users\joshs\Downloads\geckodriver-v0.35.0-win32\geckodriver.exe"

# Set up Firefox options with headless mode enabled
options = Options()
options.binary_location = r"C:\Program Files\Mozilla Firefox\firefox.exe"  # Path to Firefox
options.add_argument("--headless")  # Run in headless mode (no browser window)

# Function to automate the voting process in a new browser window
def automate_vote(vote_url, geckodriver_path):
    # Set up the Selenium WebDriver for Firefox
    driver = webdriver.Firefox(service=Service(geckodriver_path), options=options)

    try:
        # Navigate to the voting website
        driver.get(vote_url)
        
        # Wait until the page is loaded and the voting option is available
        wait = WebDriverWait(driver, 10)  # Wait up to 10 seconds
        vote_option = wait.until(EC.presence_of_element_located((By.ID, "epoll_poll_option_label_12491153341149")))

        # Scroll down 75% of the page height using JavaScript
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight * 0.75);")

        # Wait for the page to render after scrolling
        time.sleep(2)

        # Scroll the vote option into view in case it's still off-screen
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", vote_option)

        # Click the radio button directly using JavaScript
        driver.execute_script("arguments[0].click();", vote_option)

        # Optional: wait for the page to register the click
        time.sleep(1)

        # Hide any obstructing element (like ads) using JavaScript
        driver.execute_script("""
            var element = document.querySelector('.spiny-ai-br-container');
            if (element) {
                element.style.display = 'none';
            }
        """)

        # Wait for the final submit button to be clickable
        final_submit_button = wait.until(EC.element_to_be_clickable((By.ID, "epoll_opinion_vote_button")))

        # Click the final submit button to cast the vote
        driver.execute_script("arguments[0].click();", final_submit_button)

        # Optional: wait for a few seconds to observe the result of the vote
        time.sleep(5)

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        # Close the browser after voting
        driver.quit()

# URL of the voting website
vote_url = "https://westcoastpreps.com/poll/bay-area-mens-athlete-of-the-week-6/"

# Set batch size to 15 browsers at a time
batch_size = 15

# This flag will control the loop
keep_running = True

# Function to run browsers in batches
def run_in_batches():
    global keep_running
    total_votes = 0
    while keep_running:
        print(f"Starting a new batch of {batch_size} browsers")

        # Use ThreadPoolExecutor to run multiple browsers in parallel
        with ThreadPoolExecutor(max_workers=batch_size) as executor:
            futures = [executor.submit(automate_vote, vote_url, geckodriver_path) for _ in range(batch_size)]
            for future in futures:
                try:
                    future.result()  # Ensure any exceptions are raised
                except Exception as e:
                    print(f"Error during execution: {e}")

        total_votes += batch_size
        print(f"Total votes so far: {total_votes}")
        time.sleep(2)  # Optional: Add a slight delay between batches

# Function to listen for Enter key press to stop
def wait_for_enter():
    global keep_running
    input("Press Enter to stop...\n")
    keep_running = False

# Start the voting process in a separate thread
voting_thread = threading.Thread(target=run_in_batches)
voting_thread.start()

# Wait for the Enter key press to stop the voting process
wait_for_enter()

# Wait for the voting thread to finish
voting_thread.join()

print("Voting stopped.")
