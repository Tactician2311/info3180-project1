# Project 1 - Property Listing Flask App

A Flask web application for listing and viewing real estate properties.

## Setup Instructions

### 1. Clone and enter the project directory
```bash
git clone <your-repo-url>
cd flask_app
```

### 2. Create and activate a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate       # Linux/macOS
venv\Scripts\activate          # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Copy `.env` and fill in your values:
```bash
cp .env .env.local
```

Edit `.env`:
```
FLASK_APP=wsgi.py
FLASK_DEBUG=True
SECRET_KEY=your-very-secret-key
DATABASE_URL=postgresql://username:password@localhost/properties_db
```

### 5. Create the PostgreSQL database
```bash
psql -U postgres
CREATE DATABASE properties_db;
\q
```

### 6. Run database migrations
```bash
flask db upgrade
```

### 7. Run the application
```bash
flask run
```

Visit `http://127.0.0.1:5000` in your browser.

---

## Routes

| Route | Method | Description |
|---|---|---|
| `/properties/create` | GET / POST | Form to add a new property |
| `/properties` | GET | List all properties |
| `/properties/<id>` | GET | View a single property |

## Project Structure

```
flask_app/
├── app/
│   ├── __init__.py          # App factory
│   ├── models.py            # Property database model
│   ├── forms.py             # Flask-WTF form
│   ├── properties.py        # Blueprint with all routes
│   ├── static/
│   │   └── uploads/         # Uploaded property photos
│   └── templates/
│       ├── base.html
│       ├── header.html
│       └── properties/
│           ├── create.html
│           ├── index.html
│           └── view.html
├── migrations/
│   ├── env.py
│   ├── alembic.ini
│   ├── script.py.mako
│   └── versions/
│       └── a1b2c3d4e5f6_create_properties_table.py
├── config.py
├── wsgi.py
├── requirements.txt
└── .env
```
