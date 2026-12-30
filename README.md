# Equity Crowdfunding Platform

A Django web application that connects entrepreneurs who want to raise capital with investors who want to own a share of early-stage companies.

<!-- Once the app is hosted, add the link here:
**Live Demo:** https://your-app-url
-->

> This is a learning/demo project. Wallet funds are simulated and no real money is transferred.

## Features

**Entrepreneurs**
- Register an account and, on first login, register a company
- Submit company details: valuation, equity offered, revenue and profit history, office address and government certificate
- View a dashboard with investors, total investment raised and remaining equity

**Investors**
- Browse registered companies
- View company details with financial charts, revenue growth and profit margin
- Add funds to a wallet (minimum ₹1,000)
- Invest in a company and receive an equity share based on its valuation
- Track all investments on the "My Investments" page

**General**
- Separate roles for investors and entrepreneurs
- Django admin panel for managing companies
- Contact page (the form does not yet save or email messages)

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Django 4.2 |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript, Bootstrap 5 |
| Libraries | Chart.js, Font Awesome |

## Getting Started

### Prerequisites
- Python 3.8 or later
- Git

### Installation

```bash
# Clone the repository
git clone https://github.com/meetprajap/Equity-Crowd-Funding.git
cd Equity-Crowd-Funding/project

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install Django
pip install "Django==4.2.19"

# Set up the database
python manage.py migrate

# Create an admin account (optional)
python manage.py createsuperuser

# Run the server
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser. The admin panel is at http://127.0.0.1:8000/admin/.

## How to Use

1. Register as an **Entrepreneur** and log in.
2. Fill in your company registration form.
3. Log out, then register as an **Investor**.
4. Add funds to your wallet.
5. Open a company, review its financials and invest.

## Project Structure

```
project/
├── manage.py
├── project/          # Settings and URL routing
├── entrepreneur/     # Custom user model, login, registration, entrepreneur dashboard
├── company/          # Company model and registration
├── investor/         # Investments, wallet, company details, contact
├── templates/        # HTML templates
└── media/            # Uploaded certificates
```

## Main Routes

| URL | Description |
|---|---|
| `/` | Login |
| `/register/` | Create an account |
| `/entrepreneur/home/` | Entrepreneur dashboard |
| `/company/register/` | Register a company |
| `/investor/home/` | Investor dashboard |
| `/investor/my-investments/` | Investment history |
| `/company/<id>/` | Company details |
| `/contact/` | Contact page |

## Utility Command

Delete all companies and their investments (this cannot be undone):

```bash
python manage.py delete_companies
```

## Future Improvements

- Payment gateway integration
- Approval workflow for investments
- Verification of company certificates
- Role-based access checks on all pages
- Saving and emailing contact form messages
- Production settings using environment variables

## Author

[@meetprajap](https://github.com/meetprajap)
