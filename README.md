Machine Love Garage: Bike Service Booking & Management System

📌 Project Overview

A web application for a bike service garage. Customers can browse services, book a slot online, and track the status of their bike. Staff use a password-protected admin panel to manage bookings and update service progress.

The goal is to replace phone calls and paper registers with a simple, organised booking workflow.


🎯 Project Objectives
Showcase the garage's services and prices clearly.
Let customers book a service online with their bike details.
Validate bookings (name, 10-digit mobile number, bike model, valid date).
Let customers track their booking status using their phone number.
Give staff one place to view all bookings and update their status.
Store all booking records in a database.


🛠️ Technologies Used
Python 3: backend logic.
Flask: web framework (routing, sessions, templates).
SQLite: lightweight database for bookings.
Jinja2, HTML & CSS: frontend templates and styling.
VS Code: development environment.


📂 Project Structure
bike_service/
├── app.py              # Routes, database, admin logic
├── requirements.txt
├── static/
│   ├── css/style.css
│   └── images/
└── templates/
    ├── base.html
    ├── index.html          # Home & services
    ├── book.html           # Booking form
    ├── confirmation.html   # Booking confirmation
    ├── track.html          # Status tracking
    ├── login.html          # Admin login
    └── admin.html          # Booking management

    
🗄️ Database Information

Bookings are stored in a bookings table:

Column	Description
id	Unique booking ID
name	Customer name
phone	10-digit mobile number
bike_model	Bike model
reg_no	Registration number
service	Selected service
service_date	Requested service date
notes	Extra customer notes
status	Pending / In progress / Ready / Delivered / Cancelled
created_at	Booking timestamp


🔧 Services Offered
Service	Price	Time
General service	₹899	3 hours
Full service	₹1,999	6 hours
Brake service	₹599	1.5 hours
Tyre and wheel care	₹499	1 hour
Engine diagnostics	₹749	2 hours
Wash and polish	₹399	1 hour


🔍 Project Workflow

1. Customer booking: The customer picks a service, enters their details, and submits the form. Input is validated, then saved to the database.

2. Confirmation: The customer is redirected to a confirmation page with their booking details.

3. Tracking: The customer enters their phone number on the Track page to see all their bookings and current status.

4. Admin management: Staff log in at /admin, view all bookings sorted by service date, and update each booking's status.


✨ Key Features
Online service booking with form validation
Booking confirmation page
Phone-number-based status tracking
Admin login with session handling
Five-stage status workflow
Responsive design with a custom hero banner


🚀 How to Run
Open the folder in VS Code.
Create a virtual environment:
Windows: python -m venv venv then venv\Scripts\activate
Mac/Linux: python3 -m venv venv then source venv/bin/activate
Install dependencies: pip install -r requirements.txt
Run: python app.py
Open http://127.0.0.1:5000

Admin page: http://127.0.0.1:5000/admin. Set the ADMIN_PASSWORD and SECRET_KEY environment variables before running, and don't rely on the defaults.


💡 Skills Gained
Backend web development with Flask
Database design and SQL queries with SQLite
Form handling and input validation
Session-based authentication
Template design with Jinja2, HTML and CSS
Building a complete booking workflow


🔮 Future Improvements
SMS or email booking confirmations
Daily slot limits to prevent overbooking
Customer cancellation option
Booking analytics dashboard (services by popularity, monthly bookings)
Secure tracking with an OTP or booking-ID check


🏁 Conclusion

This project shows how a small business workflow can be turned into a working web application with Python, Flask and SQLite. It gave me hands-on experience with full-stack development, from the customer-facing booking form to the staff admin panel.


Project Category: Web Development | Small Business Automation
Developed using: Python, Flask, and SQLite
