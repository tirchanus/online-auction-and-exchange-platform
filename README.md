# Online Auction and Exchange Platform

A Django-based web application for managing online auctions, placing bids, and requesting product exchanges. The project includes separate workflows for users, administrators, and bank accounts, with a MySQL database for storing application data.

## Features

### User
- Register and log in to the platform.
- Browse available auction items and view item details.
- List items for auction by providing item information, a starting amount, an auction date, and an image.
- Place bids on auction listings.
- View personal auction items and bidding details.
- Submit exchange requests by offering another product.
- Update profile information and submit feedback.
- Access payment-related pages for auction transactions.

### Administrator
- View and manage registered users and bank accounts.
- Approve user and bank registrations.
- Add and delete auction categories.
- Review auction listings.
- Review and approve or reject exchange requests.
- View user feedback.

### Bank
- Dedicated bank registration and login flow.
- Bank-specific home page.

## Technology Stack

- **Backend:** Python, Django
- **Database:** MySQL
- **Frontend:** HTML, CSS, JavaScript, Bootstrap
- **Media:** Django media uploads for auction and exchange product images

## Project Structure

```text
auction new/
├── Auction/
│   ├── settings.py       # Django project settings
│   ├── urls.py           # URL routes
│   └── wsgi.py
├── auctionapp/
│   ├── models.py         # Database model mappings
│   ├── forms.py          # Form definitions
│   ├── views.py          # Application logic
│   └── migrations/
├── Auction/templates/    # HTML templates
├── Auction/static/      # CSS, JavaScript, Bootstrap and images
├── auction.sql          # MySQL database export
└── manage.py             # Django management utility
```

## Setup and Installation

> This is a legacy Django project. Its source uses older Django URL configuration and Python 2-era syntax in parts of the application. It may require compatibility fixes before it will run on a modern Python/Django installation.

### 1. Extract the project

Extract the ZIP file and open a terminal in the project directory (the directory containing `manage.py`).

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:

```powershell
venv\Scripts\activate
```

macOS / Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

The supplied project archive does not include a `requirements.txt` file or a pinned dependency list. Install a Django version compatible with the legacy code and the MySQL database driver required by your environment. The project should be updated and tested against a supported Python/Django combination before deployment.

### 4. Create the MySQL database

Create a database named `auction`, then import the supplied SQL dump:

```bash
mysql -u root -p auction < auction.sql
```

Alternatively, import `auction.sql` using a MySQL client such as phpMyAdmin or MySQL Workbench.

### 5. Configure database settings

Open `Auction/settings.py` and update the `DATABASES` configuration to match your local MySQL credentials:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'auction',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': '127.0.0.1',
        'PORT': '3306',
    }
}
```

Do not use development credentials or the included sample database credentials in a production environment.

### 6. Run the development server

After resolving any Python/Django compatibility issues and confirming the database connection:

```bash
python manage.py runserver
```

Open the local development URL shown in the terminal, usually:

```text
http://127.0.0.1:8000/
```

## Database

The project includes `auction.sql`, which contains the MySQL schema and sample records. Tables in the dump include auction listings, categories, bidding records, exchange products, users, bank details, login information, payments, feedback, and Django authentication/session tables.

## Important Notes

- The database configuration in the supplied settings file uses a local MySQL setup; update it for your environment.
- The project archive does not include a dependency manifest. Exact package versions therefore need to be identified and tested.
- The source contains legacy Django/Python patterns. Compatibility updates may be needed, including URL routing, middleware/settings, and Python 2-style syntax.
- Review authentication, password handling, SQL queries, input validation, and payment processing before using this project beyond a local demonstration. The included SQL dump contains sample account data and should not be used as production credentials.
- Payment-related pages and database records are present, but the supplied source does not establish integration with a verified external payment gateway.

## Purpose

This project demonstrates a role-based auction workflow in which users can publish items, bid on listings, and propose product exchanges, while administrators manage platform activity.
