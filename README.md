🏍️ Machine Love Garage – Bike Service Booking Website

A web application for a motorcycle service garage. Customers can browse services and prices, book a slot online, and track their bike's service status. Staff can manage all bookings from a password-protected admin page.

-------------------------------------------------------------------------------------------------------------------------------------------------------------------

🛠️ Tools

Python • Flask • SQLite • Jinja2 • HTML • CSS

-------------------------------------------------------------------------------------------------------------------------------------------------------------------

📊 Data

Bookings are stored in a local SQLite database (bookings.db, created automatically on first run) with these columns: id, name, phone, bike_model, reg_no, service, service_date, notes, status, created_at.


-------------------------------------------------------------------------------------------------------------------------------------------------------------------

📈 Dashboard Pages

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


-------------------------------------------------------------------------------------------------------------------------------------------------------------------

👤 Author

Om Gadhari
