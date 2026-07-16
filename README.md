# AI-Powered Personal Finance Manager 💰🤖

A web-based personal finance application built with **Django**, **Bootstrap 5**, and **Scikit-Learn**. This application doesn't just record income and expenses; it uses machine learning to automatically categorize transactions based on merchant names and forecasts spending behaviors for the upcoming week using regression modeling.

The user interface has been designed with a warm, modern **Red and Brown theme** to deliver an intuitive and clean user experience.

---

## 🚀 Key Features

* **Smart Transaction Categorization (NLP):** Instead of manually picking categories, the app uses a Text Classification model (`TfidfVectorizer` + `LogisticRegression`) trained on common spending habits to automatically label expenses (e.g., entering "Starbucks" automatically drops it into *Food & Dining*).
* **AI Expenditure Forecasting:** A built-in Predictive Analysis engine (`LinearRegression`) tracks daily historical spending patterns over time to forecast estimated costs for the upcoming 7 days.
* **Relational Database Engine:** Driven completely by Django's ORM layer, tracking and storing records securely within an organized SQLite backend.
* **Modern UI Dashboard:** Styled with custom crimson red and warm brown palettes, using interactive frontend visual graphics powered by **Chart.js**.

---

## 🛠️ Tech Stack & Dependencies

* **Backend Framework:** Django (Python)
* **Frontend Design:** Bootstrap 5, Chart.js, HTML5, Vanilla JavaScript
* **Data Science & ML:** Pandas, NumPy, Scikit-Learn
* **Database:** SQLite3

---

## ⚙️ Getting Started Locally

Follow these quick steps to get the project cloned, configured, and running on your local machine.

### 1. Prerequisites
Ensure you have Python 3.x installed on your computer.

### 2. Set Up a Virtual Environment
Open your terminal in the project root directory and run:
bash
# Create the virtual environment folder
python -m venv venv

# Activate the environment (Windows)
.\venv\Scripts\activate

# Activate the environment (Mac/Linux)
source venv/bin/activate


### install require libraries
pip install django pandas scikit-learn

### Initialize the Relational SQL Database
# Create schema generation scripts
python manage.py makemigrations

# Apply scripts to initialize db.sqlite3
python manage.py migrate

# for running project server
python manage.py runserver

├── finance_manager/         # Project Root Configuration Folder
│   ├── finance/             # Core App Workspace
│   │   ├── migrations/      # SQL Tracking Architecture scripts
│   │   ├── templates/       # HTML Layout views
│   │   │   └── finance/
│   │   │       ├── base.html       # Primary Layout blueprint
│   │   │       └── dashboard.html  # Main Application interface
│   │   ├── models.py        # Database Scheme definitions
│   │   └── views.py         # App Business Logic & Machine Learning Servicing
│   ├── db.sqlite3           # Local testing Relational DB (Git Ignored)
│   └── manage.py            # Primary System execution orchestrator
├── .gitignore               # Excludes virtual environments and temporary tracking data
└── README.md                
