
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
## Outstanding Items and Future Improvements

The core transfer service has been implemented, and the main API endpoints have been tested. However, due to the time available, the following areas could benefit from further work:

1. **Fee Calculation Unit Tests:** The fee calculation logic has been corrected and integrated into the API. Dedicated unit tests covering all five scenarios specified in Task 2 have not yet been added.

2. **Docker Configuration:** The Dockerfile and Docker Compose configuration have been created. The complete setup still requires further verification to ensure the API and database start together as required.

3. **Environment Configuration:** The `.env.example` file has been provided. Further verification of environment variable loading and configuration is still required.

4. **Presentation:** If shortlisted, a demonstration of the application will be given, covering the API operations, database queries and design decisions.

### Future Improvements

- Expand automated test coverage.
- Improve error handling and logging.
- Strengthen deployment and configuration testing.
- Introduce authentication and additional security features.