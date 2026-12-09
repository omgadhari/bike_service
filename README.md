🏍️ Machine Love Garage – Bike Service Booking Website

A web application for a motorcycle service garage. Customers can browse services and prices, book a slot online, and track their bike's service status. Staff can manage all bookings from a password-protected admin page.

-------------------------------------------------------------------------------------------------------------------------------------------------------------------

🛠️ Tools

Python • Flask • SQLite • Jinja2 • HTML • CSS

-------------------------------------------------------------------------------------------------------------------------------------------------------------------

📊 Data

Bookings are stored in a local SQLite database (bookings.db, created automatically on first run) with these columns: id, name, phone, bike_model, reg_no, service, service_date, notes, status, created_at.

-------------------------------------------------------------------------------------------------------------------------------------------------------------------

🔧 Services Offered
Service	Price	Time
General service	₹899	3 hours
Full service	₹1,999	6 hours
Brake service	₹599	1.5 hours
Tyre and wheel care	₹499	1 hour
Engine diagnostics	₹749	2 hours
Wash and polish	₹399	1 hour

-------------------------------------------------------------------------------------------------------------------------------------------------------------------

🎯 Features
Home page with services, prices, and a hero banner
Online booking form with server-side validation (name, 10-digit mobile number, bike model, service, and a date that is today or later)
Booking confirmation page with a booking number
"Track my bike" page: look up bookings by mobile number
Staff login and bookings dashboard
Status updates: Pending • In progress • Ready • Delivered • Cancelled
Responsive layout for mobile and desktop

-------------------------------------------------------------------------------------------------------------------------------------------------------------------

📄 Pages
Home (/)
Book a Service (/book)
Booking Confirmation (/confirmation/<id>)
Track My Bike (/track)
Staff Login (/admin/login)
Admin Bookings Dashboard (/admin)

-------------------------------------------------------------------------------------------------------------------------------------------------------------------

📂 Project Structure
bike_service/
├── app.py
├── requirements.txt
├── README.md
├── static/
│   ├── css/style.css
│   └── images/
│       ├── hero.jpg
│       └── original.png
└── templates/
    ├── base.html
    ├── index.html
    ├── book.html
    ├── confirmation.html
    ├── track.html
    ├── login.html
    └── admin.html

-------------------------------------------------------------------------------------------------------------------------------------------------------------------
    
🚀 How to Run
Clone the repository and open the folder in VS Code
Create and activate a virtual environment:
Windows: python -m venv venv then venv\Scripts\activate
Mac/Linux: python3 -m venv venv then source venv/bin/activate
Install dependencies: pip install -r requirements.txt
Run the app: python app.py
Open http://127.0.0.1:5000

Staff page: http://127.0.0.1:5000/admin (default password admin123). Before deploying, set the ADMIN_PASSWORD and SECRET_KEY environment variables to your own values.

-------------------------------------------------------------------------------------------------------------------------------------------------------------------

👤 Author

Om Gadhari
