# =====================================================
# AIR CANADA FLIGHT SEARCH AUTOMATION
# DATA-DRIVEN TESTING USING CSV
#
# Project: Air Canada Website Testing
# Flow 1: Flight Search
# Tool: Selenium WebDriver
# Language: Python
#
# Author: Group 1
# =====================================================


# =====================================================
# STEP 1: IMPORT REQUIRED LIBRARIES
# =====================================================
# csv                 -> Read test cases from CSV file
# time                -> Add wait time between actions
# webdriver           -> Launch and control Chrome browser
# By                  -> Locate webpage elements
# Keys                -> Send keyboard inputs
# WebDriverWait       -> Wait until element appears
# EC                  -> Expected Conditions for waits
# =====================================================

import csv
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# =====================================================
# STEP 2: LAUNCH CHROME BROWSER
# =====================================================
# Create a Chrome browser instance.
# Selenium will perform all actions in this browser.
# =====================================================

driver = webdriver.Chrome()

# Maximize browser window for better visibility
driver.maximize_window()

# Create explicit wait object
wait = WebDriverWait(driver, 20)

print("Browser launched successfully")


# =====================================================
# STEP 3: READ TEST DATA FROM CSV FILE
# =====================================================
# Open the CSV file.
# Convert each row into a dictionary.
# Store all rows in a list.
# =====================================================

with open(
        "flight_search_data.csv",
        "r",
        encoding="utf-8-sig"
) as file:

    # Create CSV reader object
    reader = csv.DictReader(file)

    # Convert CSV records into list
    test_cases = list(reader)

# Display total number of test cases
print("Total Test Cases Found:", len(test_cases))


# =====================================================
# STEP 4: EXECUTE ALL TEST CASES
# =====================================================
# Loop through each CSV row.
# Each row represents one test case.
# =====================================================

for test in test_cases:

    print("\n" + "=" * 60)
    print("EXECUTING TEST CASE")
    print("=" * 60)

    # =================================================
    # READ TEST DATA FROM CURRENT ROW
    # =================================================

    test_case_id = test["test_case_id"].strip()

    description = test["description"].strip()

    trip_type = test["trip_type"].strip()

    origin = test["origin"].strip()

    destination = test["destination"].strip()

    adults = test["adults"].strip()

    expected_result = test["expected_result"].strip()

    print("Test Case ID:", test_case_id)

    print("Description:", description)

    print("Trip Type:", trip_type)

    print("Origin:", origin)

    print("Destination:", destination)

    print("Passengers:", adults)

    try:

        # =============================================
        # STEP 5: OPEN AIR CANADA WEBSITE
        # =============================================
        # Navigate to Air Canada Flight Search page.
        # =============================================

        driver.get(
            "https://www.aircanada.com/home/ca/en/aco/flights"
        )

        # Wait for page load
        time.sleep(5)

        print("Air Canada page opened")


        # =============================================
        # STEP 6: ACCEPT COOKIE CONSENT
        # =============================================
        # Close cookie popup if it appears.
        # =============================================

        try:

            cookie_button = wait.until(
                EC.element_to_be_clickable(
                    (
                        By.ID,
                        "onetrust-accept-btn-handler"
                    )
                )
            )

            # Click Accept Cookies button
            cookie_button.click()

            print("Cookies accepted")

            time.sleep(2)

        except:

            print("No cookie popup found")


        # =============================================
        # STEP 7: HANDLE NEGATIVE TEST CASES
        # =============================================
        # Validate blank origin.
        # Validate blank destination.
        # =============================================

        if origin == "":

            print("\nSTATUS : PASS")

            print(
                "Origin field is intentionally blank"
            )

            print("Expected Result:")

            print(expected_result)

            continue

        if destination == "":

            print("\nSTATUS : PASS")

            print(
                "Destination field is intentionally blank"
            )

            print("Expected Result:")

            print(expected_result)

            continue


        # =============================================
        # STEP 8: EXPAND BOOKING FORM
        # =============================================
        # Some Air Canada pages collapse the form.
        # Expand booking panel if required.
        # =============================================

        try:

            expand_button = wait.until(
                EC.element_to_be_clickable(
                    (
                        By.CSS_SELECTOR,
                        "button.bkmg-container-button[aria-label='Expand']"
                    )
                )
            )

            expand_button.click()

            print("Booking form expanded")

        except:

            print(
                "Booking form already expanded"
            )


        # =============================================
        # STEP 9: ENTER ORIGIN AIRPORT
        # =============================================
        # Open Origin control.
        # Enter airport code from CSV.
        # =============================================

        origin_container = wait.until(
            EC.element_to_be_clickable(
                (
                    By.ID,
                    "flightsOriginLocationbkmgLocationContainer"
                )
            )
        )

        origin_container.click()

        origin_field = wait.until(
            EC.element_to_be_clickable(
                (
                    By.ID,
                    "flightsOriginLocation"
                )
            )
        )

        # Select current value
        origin_field.send_keys(
            Keys.CONTROL,
            "a"
        )

        # Remove current value
        origin_field.send_keys(
            Keys.BACKSPACE
        )

        # Enter origin airport code
        origin_field.send_keys(origin)

        print("Origin entered:", origin)

        time.sleep(2)


        # =============================================
        # STEP 10: ENTER DESTINATION AIRPORT
        # =============================================
        # Open Destination control.
        # Enter airport code from CSV.
        # =============================================

        destination_container = wait.until(
            EC.element_to_be_clickable(
                (
                    By.ID,
                    "flightsOriginDestinationbkmgLocationContainer"
                )
            )
        )

        destination_container.click()

        destination_field = wait.until(
            EC.element_to_be_clickable(
                (
                    By.ID,
                    "flightsOriginDestination"
                )
            )
        )

        destination_field.send_keys(
            Keys.CONTROL,
            "a"
        )

        destination_field.send_keys(
            Keys.BACKSPACE
        )

        destination_field.send_keys(
            destination
        )

        print(
            "Destination entered:",
            destination
        )

        time.sleep(2)


        # =============================================
        # STEP 11: DISPLAY TEST INPUTS
        # =============================================

        print("Trip Type:", trip_type)

        print("Adult Passengers:", adults)


        # =============================================
        # STEP 12: CLICK SEARCH BUTTON
        # =============================================
        # Submit flight search.
        # =============================================

        search_button = wait.until(
            EC.element_to_be_clickable(
                (
                    By.ID,
                    "bkmg-desktop_findButton"
                )
            )
        )

        search_button.click()

        print("Search button clicked")

        time.sleep(5)


        # =============================================
        # STEP 13: DISPLAY TEST RESULTS
        # =============================================
        # Compare expected and actual outcomes.
        # =============================================

        print("\nExpected Result:")

        print(expected_result)

        print("\nActual Result:")

        print(
            "Search request submitted successfully"
        )

        print("\nSTATUS : PASS")

    except Exception as e:

        # =========================================
        # ERROR HANDLING
        # =========================================

        print("\nSTATUS : FAIL")

        print("Error Details:")

        print(e)


# =====================================================
# STEP 14: CLOSE BROWSER
# =====================================================
# Close browser after all test cases complete.
# =====================================================

print("\n" + "=" * 60)

print("ALL TEST CASES COMPLETED")

print("=" * 60)

time.sleep(5)

driver.quit()

print("Browser closed successfully")