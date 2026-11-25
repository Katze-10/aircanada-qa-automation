# Air Canada Website Testing Project

## 1. Project Overview

This project focuses on testing the Air Canada website (https://www.aircanada.com) using manual and automated testing techniques.

The objective is to evaluate the functionality of selected website features, identify defects, and assess how users interact with the website.

## 2. Project Objectives

- Perform black-box testing on selected Air Canada website features.
- Automate two testing flows using Selenium, Python and Pytest.
- Test positive and negative scenarios.
- Identify and document website defects.
- Evaluate website usability and report findings.

## 3. Testing Scope

The project focuses on two main testing flows:

**Flow 1 – Flight Search**
- Search for one-way and round-trip flights.
- Validate origin, destination, travel dates and passengers.
- Test missing or invalid inputs.
- Verify search results.

**Flow 2 – Find a Booking**
- Test the Manage Booking functionality.
- Enter booking references and passenger last names.
- Test empty, invalid and fabricated booking references.
- Verify validation messages and error handling.

No real booking details or payment information will be used.

## 4. Technologies Used

- Python 3
- Selenium WebDriver
- Pytest
- PyCharm
- Git and GitHub
- CSV test data files

## 5. Project Structure

```text
AirCanada-Website-Testing/
│
├── README.md
├── .gitignore
├── flight_search_data.csv
├── manage_booking_data.csv
│
├── tests/
│   ├── test_flight_search.py
│   └── test_manage_booking.py
│
├── pages/
│   └── page_objects.py
│
└── reports/
```

*Note: The folder structure can be updated as the team develops the project.*

## 6. Installation and Setup

1. Install Python 3.
2. Clone the GitHub repository.
3. Open the project in PyCharm.
4. Create and activate a virtual environment.
5. Install the required dependencies:

```bash
pip install selenium pytest pytest-html
```

## 7. Running the Tests

Run all automated tests using:

```bash
pytest
```

Generate an HTML test report using:

```bash
pytest --html=reports/report.html --self-contained-html
```

## 8. Test Data

The project uses CSV files to provide test inputs:

- `flight_search_data.csv`: Flight search scenarios.
- `manage_booking_data.csv`: Manage Booking scenarios.

Test data will include valid and invalid inputs where applicable. No real booking information will be used.

## 9. Defect Management

Identified defects will be documented using GitHub Issues or a shared defect log.

Each defect should include:
- Defect ID and title.
- Steps to reproduce.
- Expected result.
- Actual result.
- Screenshot or evidence.
- Browser information.
- Severity and status.

## 10. Team Collaboration

The team uses GitHub for version control and collaboration.

Each member should work on their own branch, submit changes through pull requests, and receive at least one peer review before merging into the main branch.

## 11. Project Limitations

Automation may be affected by CAPTCHA, cookies, dynamic website elements or other website restrictions. Any limitations encountered will be documented in the final report.
