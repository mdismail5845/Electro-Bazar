# Electro‑Bazar 🛒

**Electro‑Bazar** is a Django-based e-commerce web application for selling electronic products.  
This project is a learning and portfolio project built by **MD Ismail** to practice full-stack Django development — from models and views to templates, user accounts, cart functionality, and deployment.

---

## 🚀 Features

- Browse product catalog  
- User authentication (login/register)  
- Add products to cart  
- Simple checkout process  
- Responsive UI for electronics store  
- Admin panel for managing products and orders  

---

## 🛠️ Tech Stack

- **Python** ≥3.8  
- **Django** ≥4.x  
- **SQLite** (default database)  
- **HTML/CSS** for frontend  

---

## 📦 Installation

Clone the repository and run all commands below in one go:

```bash
git clone https://github.com/mdismail5845/Electro-Bazar.git
cd Electro-Bazar
python -m venv venv
source venv/bin/activate   # Linux/Mac
# venv\Scripts\activate    # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
