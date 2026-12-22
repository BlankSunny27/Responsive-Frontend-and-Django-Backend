# Webiizy Web Development Internship Assignment

## Project Overview

This project was developed as part of the Web Development Internship assignment for Webiizy.

It includes a responsive business landing page inspired by Dropbox Sign and a Django backend for managing customer enquiries.

## Technologies Used

- HTML5
- CSS3
- JavaScript
- Python
- Django
- SQLite Database

## Features

### Frontend

- Responsive navigation bar.
- Hero section with call-to-action buttons.
- Product feature section.
- Workflow section.
- Mobile-friendly layout.
- Contact enquiry form.

### Backend

- Django-based application.
- Enquiry form with Name, Email, Phone Number and Message fields.
- SQLite database storage.
- Django admin panel for managing enquiries.
- Success message after form submission.
- JSON API endpoint to retrieve enquiries.

## API Endpoint

**URL:** `/api/enquiries/`

Returns submitted enquiries in JSON format, including their ID, name, email, phone number, message and submission date.

## How to Run the Project

1. Clone or download the project.
2. Open the project folder in a terminal.
3. Create a virtual environment:

   `python -m venv venv`

4. Activate the virtual environment on Windows:

   `.\venv\Scripts\Activate.ps1`

5. Install dependencies:

   `pip install -r requirements.txt`

6. Apply database migrations:

   `python manage.py migrate`

7. Start the development server:

   `python manage.py runserver`

8. Open the website:

   `http://127.0.0.1:8000/`

## Admin Panel

Open:

`http://127.0.0.1:8000/admin/`

Create a superuser using `python manage.py createsuperuser` if one does not already exist.

## Developer

Developed as part of the Webiizy Web Development Internship Assignment.
