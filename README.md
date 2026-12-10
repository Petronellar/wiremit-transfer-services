
# Wiremit Transfer Service

## Project Overview

This project is a simple money transfer API developed as part of the Wiremit Graduate Trainee Engineering practical assessment.

The API allows customers to send money to their saved recipients, calculates transfer fees, and manages transfer statuses.

## Technologies Used

- Python
- FastAPI
- SQLite
- SQL
- Pytest
- Docker
- GitHub Actions

## Transfer Fee Rules

- Minimum transfer amount: $10
- Maximum transfer amount: $1,000
- Transfer fee: 3%
- Minimum transfer fee: $2

The total transfer cost is calculated as:

Total = Transfer Amount + Transfer Fee

## Project Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd wiremit-transfer-services
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Initialise the database

```bash
python database.py
```

### 6. Start the API

```bash
python -m uvicorn main:app --reload
```

## API Documentation

After starting the application, visit:

http://127.0.0.1:8000/docs

## Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Check API health |
| POST | /transfers | Create a transfer |
| GET | /transfers/{id} | Retrieve a transfer |
| PATCH | /transfers/{id}/cancel | Cancel a pending transfer |
| GET | /customers/{id}/transfers | List customer transfers |

## Running Automated Tests

Run:

```bash
python -m pytest -v
```

## Database Files

- schema.sql: Creates the database tables.
- sample_data.sql: Inserts sample transfer records.
- queries.sql: Contains the required SQL queries.

## Docker

Build and start the application:

```bash
docker compose up --build
```

Stop the application:

```bash
docker compose down
```

The SQLite database is stored in a persistent Docker volume.

## Future Improvements

- Add authentication and authorisation.
- Integrate a real payment gateway.
- Add transaction notifications.
- Improve logging and error handling.
- Add more automated tests.
