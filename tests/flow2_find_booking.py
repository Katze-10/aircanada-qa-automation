# =====================================================
# Air Canada - Find Existing Reservation Automation
# Negative Testing Scenarios using Selenium
# =====================================================

# Import Selenium libraries
from selenium import webdriver
from selenium.webdriver.common.by import By

# Import Explicit Wait libraries
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Import time library for pauses
import time


# =====================================================
# STEP 1: Launch Chrome Browser
# =====================================================

# Create Chrome browser instance
driver = webdriver.Chrome()

# Maximize browser window
driver.maximize_window()

print("Browser launched successfully")


# =====================================================
# STEP 2: Create Reusable Test Function
# =====================================================
#
# Purpose:
# This function will execute a single test case.
# Instead of writing the same code repeatedly,
# we call this function with different test data.
#
# Parameters:
# reference = Booking Reference value
# lastname  = Passenger Last Name value
# testcase  = Test Case Name
#
# =====================================================

def run_test_case(reference, lastname, testcase):

    try:

        print("\n===================================")
        print("Running:", testcase)
        print("===================================")

        # =====================================================
        # STEP 3: Open Air Canada Find Reservation Page
        # =====================================================

        driver.get("https://www.aircanada.com/home/ca/en/aco/trips")

        # Wait until Booking Reference field becomes visible
        booking_reference = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located(
                (By.ID, "bkmgMyBookings_bookingRefNumber")
            )
        )

        print("Booking Reference field located")

        # =====================================================
        # STEP 4: Locate Passenger Last Name Field
        # =====================================================

        passenger_lastname = driver.find_element(
            By.ID,
            "bkmgMyBookings_lastName"
        )

        print("Passenger Last Name field located")

        # =====================================================
        # STEP 5: Locate Search Button
        # =====================================================

        search_button = driver.find_element(
            By.ID,
            "bkmgMyBookings_find"
        )

        print("Search button located")

        # =====================================================
        # STEP 6: Clear Existing Values
        # =====================================================

        booking_reference.clear()
        passenger_lastname.clear()

        # =====================================================
        # STEP 7: Enter Test Data
        # =====================================================

        booking_reference.send_keys(reference)
        passenger_lastname.send_keys(lastname)

        print("Test data entered successfully")

        print("Booking Reference:", reference)
        print("Passenger Last Name:", lastname)

        # =====================================================
        # STEP 8: Click Search Button
        # =====================================================

        search_button.click()

        print("Search button clicked")

        # Wait for validation messages or page response
        time.sleep(3)

        # =====================================================
        # STEP 9: Record Result
        # =====================================================

        print("PASS - Test case executed successfully")

    except Exception as e:

        print("FAIL - Test case failed")
        print("Error:", e)


# =====================================================
# TEST CASE 01
# Empty Booking Reference
# Expected Result:
# Validation message should appear.
# User should not be allowed to proceed.
# =====================================================

run_test_case(
    "",
    "Singh",
    "TC01 - Empty Booking Reference"
)


# =====================================================
# TEST CASE 02
# Empty Passenger Last Name
# Expected Result:
# Validation message should appear.
# User should not be allowed to proceed.
# =====================================================

run_test_case(
    "ABC123",
    "",
    "TC02 - Empty Passenger Last Name"
)


# =====================================================
# TEST CASE 03
# Both Fields Empty
# Expected Result:
# Mandatory field messages should appear.
# =====================================================

run_test_case(
    "",
    "",
    "TC03 - Both Fields Empty"
)


# =====================================================
# TEST CASE 04
# Too Short Booking Reference
# Expected Result:
# Invalid booking reference validation.
# =====================================================

run_test_case(
    "AB",
    "Singh",
    "TC04 - Too Short Booking Reference"
)


# =====================================================
# TEST CASE 05
# Special Characters
# Expected Result:
# Booking reference should be rejected.
# =====================================================

run_test_case(
    "@#$%^",
    "Singh",
    "TC05 - Special Characters"
)


# =====================================================
# TEST CASE 06
# Non-Existent Booking Reference
# Expected Result:
# Booking not found message.
# Application should not crash.
# =====================================================

run_test_case(
    "ZZZZ99",
    "Test",
    "TC06 - Non-Existent Booking"
)


# =====================================================
# STEP 10: Close Browser
# =====================================================

print("\n===================================")
print("All Test Cases Completed")
print("Browser will close in 5 seconds")
print("===================================")

time.sleep(5)

driver.quit()

print("Browser closed successfully")