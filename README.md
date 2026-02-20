# Intelligent Meeting Scheduling Agent

A backend scheduling system that compresses calendar data and optimizes meeting arrangements with reduced latency. The system merges multiple user calendars, computes optimal meeting slots based on priority and time preferences, and generates AI-based reasoning using the ScaleDown API.

Frontend is intentionally excluded to focus on backend intelligence and performance.

---

## Tech Stack

* Python 3.9+
* FastAPI
* Pydantic
* Requests
* ScaleDown API

---

## Features

* Calendar interval compression
* Free slot detection
* Priority-based scoring (low / medium / high)
* Time preference weighting (morning / afternoon / evening)
* AI-generated reasoning
* Fail-safe fallback if LLM fails
* Low-latency in-memory processing

---

## Project Structure

scheduler_agent/

* main.py – FastAPI entry point
* scheduler.py – Scheduling and scoring logic
* llm_agent.py – ScaleDown API integration
* models.py – Request schemas
* requirements.txt
* .env

---

## Local Setup

1. Clone repository

git clone <your_repo_url>
cd scheduler_agent

2. Create virtual environment

Windows:
python -m venv venv
venv\Scripts\activate

Mac/Linux:
python3 -m venv venv
source venv/bin/activate

3. Upgrade pip

python -m pip install --upgrade pip

4. Install dependencies

pip install -r requirements.txt

If needed, requirements.txt should contain:

fastapi
uvicorn
python-dotenv
requests
pydantic

5. Create `.env` file in root directory

SCALEDOWN_BASE_URL=[https://api.scaledown.xyz](https://api.scaledown.xyz)
SCALEDOWN_API_KEY=your_api_key_here

6. Run server

uvicorn main:app --reload

Open:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## API Usage

POST /schedule

Example request:

{
"calendars": [
{
"user_id": "user1",
"busy_intervals": [[9, 10], [13, 14]]
},
{
"user_id": "user2",
"busy_intervals": [[11, 12], [15, 16]]
}
],
"duration_minutes": 60,
"priority": "high",
"preferred_time": "morning"
}

The API returns optimized meeting slots ranked by score along with AI-generated reasoning.

---

## Optimization Approach

* Merge overlapping busy intervals
* Generate free time slots
* Score slots using priority and time preference
* Rank and return top results
* Generate reasoning via ScaleDown API

---

## Requirements

* Python 3.9+
* Valid ScaleDown API key
* Internet connection

---

This project demonstrates efficient calendar compression, intelligent slot optimization, and AI-assisted reasoning in a lightweight backend MVP.
