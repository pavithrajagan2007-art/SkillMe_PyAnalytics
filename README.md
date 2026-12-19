# PyAnalytics – Local Automation & Data Processing Hub

PyAnalytics is a Python-based expense tracking and data processing application developed as part of the SkillMe internship program.

The project is developed incrementally across weekly tasks, starting with basic CSV processing and progressing towards structured database management and web-based analytics.

## Project Progress

### Week 1 – CSV Reading and Expense Analysis

**Features implemented:**
- Read expense records from a CSV file.
- Display all expense records.
- Calculate total expenditure.
- Generate category-wise summaries.
- Identify the biggest expense.
- Interactive menu-driven application.

**Week 1 Screenshots**

![Week 1 Menu and Expenses](screenshots/Week1_01_Menu_and_Expenses.png)

![Week 1 Expense Summary](screenshots/Week1_02_Expense_Summary.png)

![Week 1 Biggest Expense](screenshots/Week1_03_Biggest_Expense.png)

### Week 2 – Classes, Modules and Clean Data

**Features implemented:**
- Created reusable `Expense` and `ExpenseTracker` classes.
- Separated application logic into Python modules.
- Added new expense records.
- Implemented case-insensitive expense searching.
- Added input validation and data cleaning.
- Detects and skips invalid CSV records.
- Saves new expenses to CSV files.
- Generates detailed JSON reports.

**Week 2 Screenshots**

![Week 2 Menu and Expenses](screenshots/Week2_01_Menu_and_All_Expenses.png)

![Week 2 Expense Summary](screenshots/Week2_02_Total_and_Category_Summary.png)

![Week 2 Add Expense](screenshots/Week2_03_Biggest_Expense_and_Add_Expense.png)

![Week 2 Search](screenshots/Week2_04_Search_Expenses.png)

![Week 2 JSON Export](screenshots/Week2_05_JSON_Export_and_Exit.png)

### Week 3 – SQLite Database and Command-Line Interface

**Features implemented:**
- Integrated SQLite database using Python's built-in `sqlite3` module.
- Created an expenses table to store expense records.
- Imported cleaned CSV records into the SQLite database.
- Prevented duplicate records during repeated imports.
- Added new expenses directly to the database.
- Retrieved and displayed stored expense records.
- Generated category-wise summaries using SQL `GROUP BY`.
- Added monthly expense summaries using the `--month` option.
- Implemented command-line subcommands using `argparse`.
- Added expense searching and JSON report export using database records.
- Implemented friendly error messages for missing files and invalid inputs.

## Project Structure

```text
SkillMe_PyAnalytics/
│
├── data/
│   ├── expenses.csv
│   └── expenses.db
│
├── screenshots/
│   ├── Week1_01_Menu_and_Expenses.png
│   ├── Week1_02_Expense_Summary.png
│   ├── Week1_03_Biggest_Expense.png
│   ├── Week2_01_Menu_and_All_Expenses.png
│   ├── Week2_02_Total_and_Category_Summary.png
│   ├── Week2_03_Biggest_Expense_and_Add_Expense.png
│   ├── Week2_04_Search_Expenses.png
│   └── Week2_05_JSON_Export_and_Exit.png
│
├── main.py
├── tracker.py
├── storage.py
├── db.py
├── report.json
├── .gitignore
└── README.md
```

## Technologies Used

- Python 3
- SQLite Database
- SQL
- CSV and JSON modules
- Object-Oriented Programming
- File Handling
- Exception Handling
- Argparse
- VS Code
- Git and GitHub

## Installation and Setup

1. Install Python 3.
2. Clone or download the repository.
3. Open the project folder in VS Code or a terminal.
4. No external Python packages are required for the command-line application.

## How to Run

Import the CSV expense records into the SQLite database:

```bash
python main.py import data/expenses.csv
```

## Available Command-Line Operations

### 1. Import Expenses

Import records from a CSV file into SQLite.

```bash
python main.py import data/expenses.csv
```

### 2. Add a New Expense

Add a new expense to the database.

```bash
python main.py add
```

### 3. Show All Expenses

Display all stored expense records.

```bash
python main.py show
```

### 4. Show Biggest Expense

Display the highest-value expense.

```bash
python main.py biggest
```

### 5. Generate Expense Summary

Display total expenditure and category-wise totals.

```bash
python main.py summary
```

### 6. Generate Monthly Summary

Display the expense summary for a particular month.

```bash
python main.py summary --month 2026-12
```

### 7. Search Expenses

Search for expenses by category or description.

```bash
python main.py search Food
```

### 8. Export JSON Report

Export expense information and summary data to `report.json`.

```bash
python main.py export
```

### 9. Display Help

View all available commands and their descriptions.

```bash
python main.py --help
```

## Learning Outcomes

- Python functions, classes and objects.
- Modular programming.
- CSV and JSON file processing.
- Data cleaning and validation.
- SQLite database operations.
- SQL queries and data aggregation.
- Command-line application development.
- Exception handling.
- Git and GitHub version control.

## Future Development

The next development phase will introduce a Flask-based web dashboard, automated testing using pytest, and an improved user interface for expense analytics.

---

**Project:** PyAnalytics – Local Automation & Data Processing Hub  
**Internship:** SkillMe