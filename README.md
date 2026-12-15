# Flask Notes API

## Project Description

Flask Notes API is a RESTful API built with Flask that allows users to create accounts, log in, manage their notes, and log out.

The API uses SQLite as its database, Flask-SQLAlchemy for database management, Flask-Migrate for database migrations, Flask-Bcrypt for password hashing, Flask-RESTful for API resources, and Marshmallow for data serialization and validation.

Each user can create, view, update, and delete their own notes. Authentication is handled using Flask sessions.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/evragitonga/module-5-summative-lab-3.git
cd module-5-summative-lab-3
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Set up the database

Apply migrations:

```bash
flask db upgrade
```

### 6. Seed the database

```bash
python seed.py
```

## Running the Application

Start the Flask development server:

```bash
python app.py
```

The API will be available at:

```text
http://127.0.0.1:5555
```

## API Endpoints

### Home

- **GET /**

  Returns a welcome message. Does not require authentication.

### Authentication

- **POST /signup**

  Creates a new user account.

  Required fields:
  - username
  - email
  - password

  Does not require authentication.

- **POST /login**

  Logs in an existing user and creates an authenticated session.

  Required fields:
  - username
  - password

  Does not require authentication.

- **DELETE /logout**

  Logs out the current user and clears their session.

- **GET /me**

  Returns the details of the currently logged-in user, including their notes.

### Notes

All note endpoints require authentication.

- **GET /notes**

  Returns all notes belonging to the currently logged-in user.

- **POST /notes**

  Creates a new note for the currently logged-in user.

  Required fields:
  - title
  - content

- **GET /notes/<id>**

  Returns a specific note belonging to the currently logged-in user.

- **PATCH /notes/<id>**

  Updates the title or content of a specific note.

  Accepts:
  - title
  - content

- **DELETE /notes/<id>**

  Deletes a specific note belonging to the currently logged-in user.

## Test Accounts

Use the following accounts to test the API:

**Account 1**
- Username: `brian05`
- Password: ` _FQnA3GyhjwQ_QYgsmqadRrX`

**Account 2**
- Username: `brianrobinson`
- Password: `TkhbyuCOhob8CkcoBtk36xxz`

Use these credentials when testing the login and authenticated endpoints.

## Technologies Used

- Python
- Flask
- Flask-RESTful
- Flask-SQLAlchemy
- Flask-Migrate
- Flask-Bcrypt
- SQLite
- Marshmallow
- Faker

## Dependencies

Project dependencies are listed in `requirements.txt`.

Main dependencies include Flask, Flask-SQLAlchemy, Flask-Migrate, SQLAlchemy, Marshmallow and Faker.
