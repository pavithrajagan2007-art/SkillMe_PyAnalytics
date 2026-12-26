# PyAnalytics – Local Automation & Data Processing Hub

A Python-based expense tracking and data processing application developed as part of my SkillMe Remote Python Engineering Internship.

PyAnalytics evolved from a basic CSV expense analyzer into a modular expense management application with SQLite database integration, command-line operations, automated testing, and a professional Flask web dashboard.

## Features

### Expense Management
- Read and process expense records from CSV files.
- Display all expense records.
- Calculate total expenditure and category-wise summaries.
- Identify the biggest expense.
- Add new expenses with input validation.
- Search expenses by category or description.
- Export expense reports to JSON.
- Store and retrieve records using SQLite.
- Prevent duplicate records during CSV import.
- Generate monthly expense summaries.

### Web Dashboard
- Professional, responsive dashboard built with Flask.
- Financial overview with total spending and transaction count.
- Recent transaction display.
- Separate Transactions page with search and category/month filters.
- Add new expenses through a web form.
- Export filtered transactions to CSV.
- Analytics page with monthly spending trends.
- Category distribution chart.
- Financial insights and spending summaries.

### Automated Testing
- Automated testing using pytest.
- Temporary SQLite databases for test isolation.
- Tests for dashboard loading, adding expenses, input validation, analytics, and month filtering.

## Technologies Used

- Python 3.14
- Flask
- SQLite
- HTML and CSS
- JavaScript
- Chart.js
- CSV and JSON
- Argparse
- Pytest
- Git and GitHub
- Visual Studio Code

## Project Structure

```text
SkillMe_PyAnalytics/
│
├── app.py
├── main.py
├── tracker.py
├── storage.py
├── db.py
├── requirements.txt
├── report.json
├── README.md
│
├── data/
│   ├── expenses.csv
│   └── expenses.db
│
├── templates/
│   ├── index.html
│   ├── expenses.html
│   └── analytics.html
│
├── tests/
│   └── test_app.py
│
└── screenshots/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/pavithrajagan2007-art/SkillMe_PyAnalytics.git
cd SkillMe_PyAnalytics
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the command-line application

```bash
python main.py --help
```

Examples:

```bash
python main.py show
python main.py summary
python main.py biggest
python main.py search Food
python main.py export
python main.py import data/expenses.csv
python main.py summary --month 2026-12
```

### 4. Run the Flask web application

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

### 5. Run automated tests

```bash
python -m pytest -v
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
- Added monthly and category-wise summaries.
- Implemented command-line arguments using argparse.
- Added error handling for invalid inputs and missing files.
- Exported database records into JSON.

### Week 4 – Flask Web Dashboard and Automated Testing

- Developed a professional web dashboard using Flask.
- Integrated the existing SQLite database.
- Displayed financial summaries and recent transactions.
- Created a separate Transactions page.
- Implemented search and category/month filters.
- Added expense entry through a web form.
- Implemented CSV export for filtered transactions.
- Developed an Analytics page with monthly spending and category charts.
- Added financial insights and spending summaries.
- Created automated tests using pytest.

**Automated Testing Results**

All six tests passed successfully:

1. Dashboard loading.
2. Adding a new expense.
3. Missing field validation.
4. Negative amount validation.
5. Analytics page loading.
6. Month filtering.

## Learning Outcomes

Through this project, I gained practical experience in:

- Python programming and file handling.
- Object-oriented programming.
- Modular code organization.
- Data validation and error handling.
- SQL and SQLite database operations.
- Command-line application development.
- Flask web application development.
- HTML, CSS, and dashboard design.
- Data visualization using Chart.js.
- Automated testing using pytest.
- Git and GitHub version control.

## Screenshots

Project screenshots are organized in the `screenshots/` directory.

Screenshots covering the CSV analysis, expense summaries, database integration, Flask dashboard, Transactions page, and Analytics page will be included here.

## Internship

**Internship:** SkillMe Remote Python Engineering Internship

**Project:** PyAnalytics – Local Automation & Data Processing Hub

**GitHub Repository:** https://github.com/pavithrajagan2007-art/SkillMe_PyAnalytics