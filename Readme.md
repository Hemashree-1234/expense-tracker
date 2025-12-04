
# Expense Tracker


A simple CLI-based Expense Tracking application built with Python and MySQL.  
It allows users to add expenses, set budgets, and view monthly and category-wise spending reports.  
The project supports **local execution** and **Docker-based deployment**, making it easy to run anywhere without installing Python or MySQL manually.



## 🚀 Features

###  Expense Management
- Add expenses with **amount**, **category**, **date**, and **description**
- Auto-creates new categories on the fly

###  Budget Management
- Set monthly or default yearly budgets for each category
- Support for budget alert thresholds (e.g., alert when 10% remaining)

###  Reports
- Monthly total spending report
- Category-wise spending vs budget report
- Alerts for overspending or near-threshold remaining budget

###  Automatic Database Setup
- Tables created automatically on first run
- Default categories seeded (`Food`, `Transport`, `Entertainment`, `Bills`, `Groceries`)



## 🗂️ Project Structure
```
expense-tracker/
│── app.py
│── db.py
│── models.py
│── config.py
│── requirements.txt
│── Dockerfile
│── docker-compose.yml
└── README.md
```


## ⚙️ Technologies Used

- **Python 3.10**
- **MySQL 8.0**
- **Docker + Docker Compose**
- **mysql-connector-python**

---

# 🟦 Running the Project Locally (Without Docker)

 **1. Create virtual environment**
```bash
python -m venv venv
```
**2. Activate environment**

Windows:
```bash
venv\Scripts\activate
```

Linux/macOS:
```bash
source venv/bin/activate
```
**3. Install dependencies**
```bash
pip install -r requirements.txt
```
**4. Configure MySQL**

Update config.py if needed:
```bash
DB_CONFIG = {
    "host": "localhost",
    "user": "your_mysql_user",
    "password": "your_mysql_password",
    "database": "expense_tracker"
}
```

**5. Run the application**
```bash
python app.py
```

### **Running the Project Using Docker**
**1. Make sure Docker & Docker Compose are installed**

**2. Clone the repository**
```bash
git clone https://github.com/Hemashree-1234/expense-tracker.git
cd expense-tracker
```

**3. Build and run the containers**
```bash
docker-compose run app
```
Docker will:

- Build the Python app image

- Pull MySQL 8.0

- Auto-create database tables

- Start the CLI app inside the container

**4. Stop containers**
```
docker-compose down
```
**5. Remove all containers and volumes**
```
docker-compose down -v
```
