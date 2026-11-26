# 🎓 Student Management System

## 📌 Project Overview

The **Student Management System** is a web-based application developed using **Python and Django**. It helps manage student details and academic marks easily through a simple and user-friendly interface.

This project allows users to add, view, search, update, and delete student records.

## ✨ Features

- ➕ **Add Student:** Register new student details.
- 🔍 **View Student:** Search student information using roll number.
- ✏️ **Edit Student:** Update existing student details.
- 🗑️ **Delete Student:** Remove student records.
- 📚 **Add Marks:** Enter marks for individual students.
- 🔄 **Update Marks:** Update previously entered marks.
- ⚠️ **Duplicate Validation:** Prevent duplicate roll numbers.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| 🐍 Python | Backend Programming |
| 🌐 Django | Web Framework |
| 🎨 HTML | Web Page Structure |
| 🖌️ CSS | Web Page Styling |
| 🗄️ SQLite | Database |
| 🐙 Git & GitHub | Version Control |

## 📂 Project Structure

```text
Student-Management-System/
│
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── studentproject/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
└── student/
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    ├── apps.py
    ├── tests.py
    │
    ├── migrations/
    │
    └── templates/
        ├── base.html
        ├── add_student.html
        ├── add_marks.html
        ├── view_student.html
        ├── edit_student.html
        └── delete_student.html
```

## ⚙️ Installation and Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Ronanki-bala/Student-Management-System.git
```

### 2️⃣ Open the Project Folder

```bash
cd Student-Management-System
```

### 3️⃣ Create a Virtual Environment

```bash
python -m venv venv
```

### 4️⃣ Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5️⃣ Install Required Packages

```bash
pip install -r requirements.txt
```

### 6️⃣ Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7️⃣ Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

http://127.0.0.1:8000/

## 🖥️ Project Output
### 🔍 View Student Page
<img width="1917" height="895" alt="Screenshot 2026-11-26 180425" src="https://github.com/user-attachments/assets/773a768f-e61a-4a10-9ec6-6cfb9f07b8c8" />


## 🚀 Application Modules

1. Student Registration
2. Student Marks Management
3. Student Search and View
4. Student Details Update
5. Student Record Deletion

## 🔮 Future Enhancements

- 👤 Student Login and Authentication
- 📊 Student Performance Dashboard
- 🧮 Automatic Marks and Percentage Calculation
- 📄 Generate Student Report Cards
- 📥 Export Student Reports to PDF and Excel


## 🎯 Project Purpose

This project was developed to gain practical knowledge of Python, Django, database management, and web application development.

---

⭐ **If you find this project useful, feel free to explore the repository!**

❤️ Thank you for visiting my project!
