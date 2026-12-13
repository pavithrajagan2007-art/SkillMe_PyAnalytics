# PyAnalytics – Local Automation & Data Processing Hub

PyAnalytics is a Python-based expense tracking and data processing application developed as part of the SkillMe internship program.

The project is developed incrementally across weekly tasks, starting with basic CSV processing and progressing towards structured data management and web-based analytics.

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

## Project Structure

```text
SkillMe_PyAnalytics/
│
├── data/
│   └── expenses.csv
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
├── report.json
└── README.md
```

## Technologies Used

- Python 3
- CSV and JSON modules
- Object-Oriented Programming
- File Handling
- VS Code
- Git and GitHub

## How to Run

1. Install Python 3.
2. Clone or download the repository.
3. Open the project folder in VS Code.
4. Run the following command:

```bash
python main.py
```

## Application Menu

1. Show All Expenses
2. Show Total and Category Summary
3. Show Biggest Expense
4. Add New Expense
5. Search Expenses
6. Export Report to JSON
7. Exit

## Learning Outcomes

- Python functions, classes and objects.
- Modular programming.
- CSV and JSON file processing.
- Data cleaning and validation.
- Exception handling.
- Git and GitHub version control.

## Future Development

The next development phase will introduce SQLite database integration, followed by a Flask-based web dashboard and automated testing.

---

**Project:** PyAnalytics – Local Automation & Data Processing Hub  
**Internship:** SkillMe