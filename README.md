# Django CRUD Application

## 📌 Overview

This is a simple CRUD (Create, Read, Update, Delete) application built using Django.
Users can sign up, log in, and manage their own data (phone and address).

---

## 🚀 Features

* User Signup & Login
* Add Data (Create)
* View Data (Read)
* Update Data
* Delete Data

---

## 🛠 Technologies Used

* Python
* Django
* HTML, CSS, Bootstrap
* MySQL (via XAMPP or standalone MySQL server)

---

## ⚙️ How to Run

### 🔹 1. Install Requirements

```
pip install django
pip install mysqlclient
```

---

### 🔹 2. Setup MySQL Database

1. Install MySQL:

   * XAMPP: https://www.apachefriends.org/index.html
   * MySQL Server: https://dev.mysql.com/downloads/

2. Start MySQL server

3. Open phpMyAdmin or MySQL CLI

4. Create database:

```
CREATE DATABASE crud_db;
```

---

### 🔹 3. Configure Database

Make sure your `settings.py` has:

```
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'crud_db',
        'USER': 'root',
        'PASSWORD': '',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

---

### 🔹 4. Run Migrations

```
python manage.py makemigrations
python manage.py migrate
```

---

### 🔹 5. Run Server

```
python manage.py runserver
```

---

### 🔹 6. Open in Browser

```
http://127.0.0.1:8000/
```

---

## 🔄 CRUD Operations

* **Create:** Add phone and address
* **Read:** Display user data
* **Update:** Edit existing data
* **Delete:** Remove data

---

## 🔐 Authentication

* User Signup
* User Login & Logout
* Session-based authentication
* User-specific data access

---

## 💡 Note

This project uses MySQL database.
Make sure MySQL/XAMPP server is running before executing the project.

---

## 📦 Additional Information

* Default MySQL username: root
* Default password: (empty)
* Database name: crud_db

If MySQL is not available, you can modify `settings.py` to use SQLite for quick testing.

---

## 👨‍💻 Author

* Sreejith


