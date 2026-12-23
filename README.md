# PyAnalytics – Local Automation & Data Processing Hub

A Python-based expense tracking and data processing project developed during my SkillMe remote Python internship.

PyAnalytics started as a simple CSV expense analyzer and gradually evolved into a modular expense management application with SQLite database integration, reporting, and an interactive menu.

## Features

- Read and process expense records from CSV files.
- Display all expense records.
- Calculate total expenditure and category-wise summaries.
- Identify the biggest expense.
- Add new expenses with validation.
- Search expenses by category or description.
- Export expense reports to JSON.
- Store and retrieve records using SQLite.
- Prevent duplicate records during CSV import.
- Generate monthly expense summaries.
- Interactive menu and command-line interface.

## Technologies Used

- Python
- SQLite
- CSV
- JSON
- Argparse
- Git and GitHub
- Visual Studio Code

## Project Structure

```text
SkillMe_PyAnalytics/
│
├── main.py
├── tracker.py
├── storage.py
├── db.py
├── report.json
├── README.md
│
├── data/
│   ├── expenses.csv
│   └── expenses.db
│
└── screenshots/
    ├── Week1_01_Menu_and_Expenses.png
    ├── Week1_02_Expense_Summary.png
    ├── Week1_03_Biggest_Expense.png
    ├── Week2_01_Menu_and_All_Expenses.png
    ├── Week2_02_Total_and_Category_Summary.png
    ├── Week2_03_Biggest_Expense_and_Add_Expense.png
    ├── Week2_04_Search_Expenses.png
    ├── Week2_05_JSON_Export_and_Exit.png
    ├── Week3_01_SQLite_Expense_Summary.png
    ├── Week3_02_Monthly_Expense_Summary.png
    ├── Week3_03_SQLite_Database_Records.png
    ├── Week3_04_CSV_Import_and_Duplicate_Prevention.png
    ├── Week3_05_CLI_Commands_and_Help.png
    ├── Week3_06_Error_Handling.png
    └── Week3_07_SQLite_JSON_Export.png
```

## How to Run

Clone the repository:

```bash
git clone https://github.com/pavithrajagan2007-art/SkillMe_PyAnalytics.git
cd SkillMe_PyAnalytics
```

Run the application:

```bash
python main.py
```

The interactive menu will appear.

## Interactive Menu

The application provides the following options:

1. Show All Expenses
2. Show Total and Category Summary
3. Show Biggest Expense
4. Add New Expense
5. Search Expenses
6. Export Report to JSON
7. Import CSV into SQLite
8. Monthly Expense Summary
9. Exit

## Command-Line Interface

The application also supports individual commands:

```bash
python main.py show
python main.py summary
python main.py biggest
python main.py add
python main.py search Food
python main.py export
python main.py import data/expenses.csv
python main.py summary --month 2026-12
```

## Weekly Progress

### Week 1 – CSV Reading and Expense Summary

- Read expense records from a CSV file.
- Displayed all expense records.
- Calculated total and category-wise expenditure.
- Identified the biggest expense.
- Created a menu-driven Python application.

### Week 2 – Classes, Modules and Clean Data

- Applied object-oriented programming using Python classes.
- Separated the project into reusable modules.
- Added new expense functionality.
- Implemented expense searching and validation.
- Added JSON report generation.

### Week 3 – SQLite Database Integration and Error Handling

- Integrated an SQLite database.
- Imported CSV records into SQLite.
- Implemented duplicate prevention.
- Added SQL-based monthly and category summaries.
- Implemented command-line arguments using argparse.
- Added error handling for invalid inputs and missing files.
- Exported database records into JSON.
- Added an interactive menu while retaining CLI functionality.

## Learning Outcomes

Through this project, I practised:

- Python programming and file handling.
- Object-oriented programming.
- Modular code organization.
- Data validation and error handling.
- SQL and SQLite database operations.
- Command-line application development.
- JSON data processing.
- Git and GitHub version control.

## Internship

Developed as part of my **SkillMe Remote Python Engineering Internship**.

**Project:** PyAnalytics – Local Automation & Data Processing Hub

**GitHub:** https://github.com/pavithrajagan2007-art/SkillMe_PyAnalytics




## Week 4 – Flask Web Dashboard

### Features
- Developed a web-based dashboard using Flask.
- Integrated the existing SQLite database.
- Displayed total expenses and category-wise summaries.
- Added new expenses through a web form.
- Implemented input validation and error messages.
- Verified database persistence after refreshing the dashboard.

### Automated Testing
Created four automated tests using Python unittest:
1. Dashboard loading.
2. Adding a new expense.
3. Missing field validation.
4. Negative amount validation.

All four tests passed successfully.

### Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- unittest
