# SmartPet

A Django learning project that provides a responsive pet-services information website and a contact form with a REST API. This is an early-stage prototype, not a production service.

## Features

- Home, service, contact, about, explore, animal details, terms and privacy pages
- Contact form backed by Django REST Framework and SQLite
- Django admin for local development

Login, sign-up and selling routes are incomplete and not supported in this version.

## Run locally

Requirements: Python 3.12 (tested) and Git.

```bash
git clone https://github.com/Siva22223333/Smartpet.git
cd Smartpet
python -m venv .venv
```

Activate the environment: Windows PowerShell: `.\.venv\Scripts\Activate.ps1`; macOS/Linux: `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Visit http://127.0.0.1:8000/. Migrations create the local SQLite database. Do not commit database files or credentials; use only dummy data for local tests. Development mode must not be exposed publicly.

To run the admin locally, create your own user using `python manage.py createsuperuser`.

## Test

```bash
python manage.py check
python manage.py test
```

Tests use an isolated database. They cover public page rendering, contact submission and invalid field length.

## Project structure

- `pet/` – Django project configuration and routing
- `smartpet/` – app views, models, templates, static assets, API, migrations and tests
- `manage.py` – Django management entry point

## Contribute

Report reproducible bugs using GitHub Issues, or open a pull request with a focused change and tests. Never include personal data, production credentials, or real contact-form submissions in an issue or commit. Useful starting points: accessibility, mobile styling, form validation, and completing unfinished routes.

## License

[MIT](LICENSE). Copyright 2026 Siva Shanmugam R.
