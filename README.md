# SpendWise – Personal Expense Tracker & Spending Analytics Dashboard

## Overview

SpendWise is a personal expense tracking and spending analytics dashboard built with Python, FastAPI, SQLite, HTML, CSS, and JavaScript.

The application allows users to record shopping trips, track individual purchases, and analyze their spending habits through interactive charts and date-based filtering.

The goal of this project is to make it easier to organize personal expenses and understand where money is being spent.

## Features

- **Expense Tracking:** Add shopping trips with store names, purchase dates, item names, prices, and categories.
- **Spending Summary:** View total spending and the number of shopping trips.
- **Spending by Category:** Analyze expenses across different purchase categories using a pie chart.
- **Spending by Store:** Compare spending across different stores using a bar chart.
- **Monthly Spending:** Track spending trends over time using a line chart.
- **Date Filtering:** Filter shopping trips and analytics by a selected date range.
- **Interactive Dashboard:** Automatically refresh dashboard information and charts when expenses are added or filters are changed.
- **SQLite Database:** Store shopping trips and purchase information locally.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend application logic |
| FastAPI | Backend API |
| SQLite | Database management |
| SQL | Data retrieval, filtering, and aggregation |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Frontend functionality |
| Chart.js | Interactive data visualizations |
| Git & GitHub | Version control |

## Project Structure

```text
spendwise/
├── backend/
│   ├── database.py
│   ├── main.py
│   └── models.py
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/wc7899/spendwise.git
cd spendwise
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

For macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the backend server

```bash
uvicorn backend.main:app --reload
```

The FastAPI backend will run at:

http://127.0.0.1:8000

### 6. Open the dashboard

In a separate Terminal window, navigate to the project folder and run:

```bash
open frontend/index.html
```

You can now use the SpendWise dashboard.

## Database

SpendWise uses SQLite to store shopping trips and purchase items.

The database includes two main tables:

- **shopping_trips:** Stores store names and purchase dates.
- **purchase_items:** Stores item names, prices, categories, and associated shopping trip IDs.

SQL queries are used to retrieve and aggregate expense information for the dashboard.

The local database file is excluded from GitHub through `.gitignore`.

## Future Improvements

- Receipt image uploads and automatic data extraction using AI.
- Mobile-friendly dashboard layout.
- Progressive Web App (PWA) support for iPhone installation.
- Additional spending insights and analytics.
- Data export functionality.

## What I Learned

Through building SpendWise, I gained practical experience with:

- Developing a REST API using FastAPI.
- Designing and querying a relational SQLite database.
- Writing SQL queries to filter, join, and aggregate data.
- Connecting a JavaScript frontend to a Python backend.
- Creating interactive charts with Chart.js.
- Debugging frontend and backend integration issues.
- Using Git and GitHub for version control.

## Author

**Winnie Chen**

GitHub: https://github.com/wc7899