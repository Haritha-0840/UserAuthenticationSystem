# Flask User Authentication System

## Overview

This project is a **Flask-based User Authentication System** developed as **Task 2** of the **Python Full Stack Web Development Internship**.

The application allows users to securely register, log in, manage user information, and log out using Flask sessions. Passwords are securely stored using hashing techniques to improve application security.

---

## Features

- User Registration
- Secure Password Hashing
- User Login Authentication
- Session Management
- Protected Dashboard
- Edit User Information
- Delete User
- User Logout
- SQLite Database Integration
- Responsive User Interface

---

## Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- Werkzeug Security
- Flask Sessions

---

## Project Structure

```
UserManagementApp/
│
├── app.py
├── database.db
├── README.md
│
├── templates/
│   ├── register.html
│   ├── login.html
│   ├── dashboard.html
│   └── edit.html
│
├── static/
│   └── style.css
│
└── screenshots/
    ├── registration.png
    ├── login.png
    └── dashboard.png
```

---

## Authentication Flow

1. User registers with name, email, phone number, and password.
2. The password is securely hashed before storing it in the SQLite database.
3. The user logs in using their email and password.
4. Credentials are verified using password hash comparison.
5. A Flask session is created after successful login.
6. The user is redirected to the dashboard.
7. The dashboard allows authenticated users to:
   - View registered users
   - Edit user details
   - Delete users
8. Clicking **Logout** destroys the session and redirects the user to the login page.

---

## How to Run the Project

### 1. Clone the Repository

```bash
git clone <repository-url>
```

### 2. Navigate to the Project Folder

```bash
cd UserManagementApp
```

### 3. Install Flask

```bash
pip install flask
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

```
http://127.0.0.1:5000/
```

---


## Security Features

- Password hashing using Werkzeug
- Session-based authentication
- Protected dashboard routes
- Unique email validation
- Secure login and logout mechanism

---

## Learning Outcomes

Through this project, I learned:

- Building authentication systems using Flask
- Password hashing and verification
- Session management
- SQLite database operations
- CRUD functionality with authentication
- Creating secure web applications

---

## Developed By

**Haritha Ramesh**

Python Full Stack Web Development Intern

---

## 📄 License

This project is developed for educational and internship purposes.