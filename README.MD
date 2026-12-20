# 🛒 E-Commerce Login System

<p align="center">
  A simple and interactive E-Commerce Registration & Login Application built using Python, Streamlit, and MySQL.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-Framework-FF4B4B?logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/MySQL-Database-4479A1?logo=mysql" alt="MySQL">
  <img src="https://img.shields.io/badge/Status-Completed-success" alt="Status">
</p>

---

## 📌 About the Project

The **E-Commerce Login System** is a beginner-friendly web application developed using Python and Streamlit, with MySQL as its database.

It allows users to register by providing their username, password, and address. Registered users can then log in using their credentials.

This project demonstrates how Python applications can connect with MySQL databases and how Streamlit can be used to create interactive web interfaces.

## ✨ Features

- 📝 **User Registration** – Register with username, password, and address.
- 🔐 **User Login** – Authenticate users using their login credentials.
- 🗄️ **MySQL Integration** – Store and retrieve user information.
- ⚡ **Interactive Interface** – Simple and user-friendly Streamlit interface.
- ✅ **Registration Feedback** – Display success and error messages.
- 🎈 **Login Feedback** – Welcome message and visual feedback after successful login.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Web interface |
| MySQL | Database management |
| mysql-connector-python | Python–MySQL connectivity |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
ecommerce-login-streamlit/
│
├── login.py              # Main Streamlit application
├── requirements.txt    # Project dependencies
├── .gitignore          # Files excluded from Git
└── README.md           # Project documentation
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/gayatripachpande99/ecommerce-login-streamlit.git
```

### 2. Navigate to the project folder

```bash
cd ecommerce-login-streamlit
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```powershell
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## 🗄️ MySQL Database Setup

Open MySQL Workbench or your MySQL terminal and execute:

```sql
CREATE DATABASE ecommerce;

USE ecommerce;

CREATE TABLE registration (
    uname VARCHAR(22),
    password VARCHAR(22),
    address VARCHAR(220)
);
```

Configure your MySQL connection details in the application before running it. Keep database credentials private and do not upload them to GitHub.

## ▶️ Run the Application

Execute the following command:

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 📸 Application Screenshots

_Add your project screenshots here._

For example:

```markdown
![Registration and Login Page](screenshots/homepage.png)
```

## 🎯 Learning Outcomes

Through this project, I learned:

- How to connect Python with a MySQL database.
- How to perform INSERT and SELECT operations.
- How to create interactive web applications using Streamlit.
- How to implement basic user registration and login functionality.
- How to manage and upload projects using Git and GitHub.

## 🔮 Future Improvements

- Secure password hashing.
- Email verification.
- Forgot password functionality.
- User dashboard after login.
- Product listing and shopping cart.
- Improved UI and responsive design.

## 👩‍💻 Developer

**Gayatri Pachpande**

Computer Engineering Student | Python Developer

- GitHub: [@gayatripachpande99](https://github.com/gayatripachpande99)

---

<p align="center">
  ⭐ If you like this project, consider giving it a star!
</p>

<p align="center">
  Made with ❤️ using Python and Streamlit
</p>
