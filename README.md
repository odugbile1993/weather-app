# 🌦️ Weather App – AI/ML Engineer Intern Technical Assessment

**Author:** Ayodele Odugbile
**Role Applied For:** AI / ML Engineer Intern
**Framework:** FastAPI

---

## 📌 Project Overview

This project is a backend weather application developed as part of a technical assessment. The application allows users to retrieve real-time weather data and 5-day forecasts for a given location and supports persistent storage of weather queries using a database with full CRUD (Create, Read, Update, Delete) functionality.

The project demonstrates clean API design, external API integration, database modeling, and backend best practices.

---

## ✅ Features

### 🌍 Weather Functionality

* Location-based weather search (city names)
* Current weather conditions
* 5-day weather forecast
* Clean, structured JSON responses
* External API integration (OpenWeatherMap)

### 🗄️ Persistence & CRUD

* SQLite database for persistence
* SQLAlchemy ORM
* Full CRUD operations:

  * Create weather queries
  * Read saved queries
  * Update queries
  * Delete queries
* Input validation (dates and locations)

---

## 🛠️ Tech Stack

* **Language:** Python 3
* **Backend Framework:** FastAPI
* **Database:** SQLite
* **ORM:** SQLAlchemy
* **External API:** OpenWeatherMap
* **Server:** Uvicorn

---

## 📂 Project Structure

```
app/
├── __init__.py
├── main.py
├── database.py
├── models.py
├── schemas.py
└── services/
    ├── __init__.py
    ├── weather_service.py
    └── geocode_service.py
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/odugbile1993/weather-app.git
cd weather-app
```

### 2️⃣ Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy requests
```

### 4️⃣ Set environment variable

```bash
export OPENWEATHER_API_KEY="your_openweather_api_key"
```

### 5️⃣ Run the application

```bash
uvicorn app.main:app --reload
```

---

## 🌐 API Endpoints

### Weather

| Method | Endpoint                   | Description                            |
| ------ | -------------------------- | -------------------------------------- |
| GET    | `/weather?location=London` | Get current weather and 5-day forecast |

### Weather Queries (CRUD)

| Method | Endpoint        | Description                |
| ------ | --------------- | -------------------------- |
| POST   | `/queries`      | Create a weather query     |
| GET    | `/queries`      | Retrieve all saved queries |
| PUT    | `/queries/{id}` | Update a query             |
| DELETE | `/queries/{id}` | Delete a query             |

---

## 🧪 Example Request

### Create a Weather Query

```json
POST /queries
{
  "location": "London",
  "start_date": "2026-01-10",
  "end_date": "2026-01-15"
}
```

### Example Response

```json
{
  "id": 1,
  "location": "London",
  "start_date": "2026-01-10",
  "end_date": "2026-01-15",
  "temperature": 6.63
}
```

---

## 📖 API Documentation

Interactive API documentation is available via Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## 🧠 Design Considerations

* SQLite chosen for simplicity and ease of setup
* SQLAlchemy ORM for clean database interactions
* Modular structure with clear separation of concerns
* Services layer used for external API interactions
* Designed to be easily extendable

---

## 🚀 Future Improvements

* User authentication
* Historical weather analytics
* Data export (CSV / JSON)
* Frontend integration (React / Next.js)
* Deployment with Docker

---

## ✅ Submission Notes

* Virtual environment and database files are excluded
* Codebase follows clean Python packaging conventions
* All requirements of the technical assessment are met

---

**Thank you for reviewing this project.**
