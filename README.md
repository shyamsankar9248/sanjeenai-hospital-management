# 🏥 Sanjeevani – Hospital Management System

**Every Touch with Compassion, Every Treatment with Excellence, Healing with Heart.**

Sanjeevani is a Django-based Hospital Management System developed to simplify hospital operations and improve the management of patient-related information. It provides an organized platform for managing hospital departments, doctors, appointments, and patient registration.

## 🚀 Project Overview

The main objective of this project is to develop a user-friendly hospital management website that helps patients explore hospital services, view available doctors, and register for appointments.

## ✨ Features

- **Home Page:** Introduction to the hospital and its services.
- **Departments:** Displays available hospital departments and their services.
- **Doctors:** Provides information about doctors and their specializations.
- **Facilities & Services:** Showcases hospital facilities and healthcare services.
- **Appointment Registration:** Allows patients to register for appointments.
- **New Patient Registration:** Collects patient information through a registration page.
- **About Us:** Provides information about the hospital.
- **Contact Us:** Displays hospital contact and emergency information.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Website structure |
| CSS3 | Styling and layout |
| JavaScript | Frontend interactions |
| SQLite | Database |
| Responsive design |

## 📂 Project Structure

```text
Sanjeevani/
│
├── manage.py
├── db.sqlite3
│
├── hospital/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── templates/
│   ├── home.html
│   ├── about.html
│   ├── contact.html
│   ├── doctors.html
│   └── departments.html
│
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
└── requirements.txt
```

*Note: Adjust the folder names and files to match your actual project structure.*

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/sanjeevani.git
```

### 2. Navigate to the Project Directory

```bash
cd sanjeevani
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## 🎯 Project Objective

This project was developed as a practical learning experience to strengthen my understanding of Python, Django, database integration, frontend development, and full-stack web application development.

## 👨‍💻 Developer

Developed as a personal web development project using Python and Django.

**Thank you for visiting the Sanjeevani Hospital Management System repository!**
