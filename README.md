# Smart Bus Tracking & Crowd Prediction System

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-2.3-black?style=flat-square&logo=flask)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange?style=flat-square&logo=mysql)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3-red?style=flat-square&logo=scikit-learn)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

> M.Tech Project — School of Computer Science and Engineering (SCOPE), VIT  
> Specialization: Information Security | February 2026

---

## Overview

A full-stack intelligent urban transit management platform that combines:
- **Real-time GPS bus tracking** via Leaflet.js interactive maps
- **ML-powered crowd prediction** using Random Forest Regression (scikit-learn)
- **Admin dashboard** with full CRUD for buses, routes, stops & passengers
- **Role-based access** for Administrators and Student Commuters

---

## Project Structure

```
SmartBusProject/
├── app.py                  # Flask app entry point
├── config.py               # DB & app configuration
├── init_db.py              # Database schema initializer
├── seed_db.py              # Seed data for demo
├── schema.sql              # Raw SQL schema
├── requirements.txt        # Python dependencies
├── routes/                 # Flask Blueprints
│   ├── auth.py             # Login / Logout
│   ├── admin.py            # Admin dashboard routes
│   ├── passenger.py        # Passenger portal routes
│   └── api.py              # REST API (tracking + prediction)
├── ml/                     # Machine Learning module
│   ├── train_model.py      # Model training script
│   └── predict.py          # Prediction helper
├── models/                 # Trained ML model files (.pkl)
├── templates/              # Jinja2 HTML templates
│   ├── base.html
│   ├── dashboard.html
│   ├── login.html
│   └── ...
├── static/                 # CSS, JS, images
│   ├── css/
│   ├── js/
│   └── images/
└── docs/                   # Diagrams & documentation
    └── class_diagram.drawio
```

---

## Database Schema

| Table | Description |
|---|---|
| `users` | Admin and passenger accounts with roles |
| `routes` | Bus routes (start, end, distance) |
| `buses` | Fleet with capacity and route assignment |
| `passenger_counts` | Historical crowd data per bus/route |
| `student_pass` | Digital QR pass linked to user |

---

## Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/<your-username>/SmartBusProject.git
cd SmartBusProject
```

### 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Database
Edit `config.py` with your MySQL credentials:
```python
DB_HOST     = 'localhost'
DB_USER     = 'root'
DB_PASSWORD = 'your_password'
DB_NAME     = 'smart_bus_db'
```

### 5. Initialize & Seed Database
```bash
python init_db.py   # Creates tables
python seed_db.py   # Inserts demo data
```

### 6. Run the App
```bash
python app.py
```
Visit → **http://127.0.0.1:5000**

---

## Default Credentials

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `admin123` |
| Passenger | `student1` | `pass123` |

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.10, Flask 2.3 |
| Database | MySQL 8.0, PyMySQL |
| ML Engine | scikit-learn, Random Forest, joblib |
| Frontend | HTML5, CSS3, JavaScript, Jinja2 |
| Maps | Leaflet.js + OpenStreetMap |

---

## Diagrams

- **System Architecture** → `docs/class_diagram.drawio` (open in [draw.io](https://app.diagrams.net))
- **Data Flow Diagram** → Chapter 4 of project report
- **Class / DB Schema** → `schema.sql`

---

## License

This project is for academic purposes under VIT University.  
MIT License — feel free to fork and extend.
