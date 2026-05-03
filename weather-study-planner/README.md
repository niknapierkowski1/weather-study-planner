# Weather Study Planner

## Description

Weather Study Planner is a microservice-based REST API project that recommends a study plan based on user preferences and weather conditions.

## Project Architecture

The project contains four main parts:

- Weather Service
- User Service
- Planner Service
- Client

The Client sends a request to the Planner Service. The Planner Service gets user preferences from the User Service and weather data from the Weather Service. It then returns a study recommendation.

## Technologies Used

- Python
- Flask
- Requests
- REST APIs
- JSON
- GitHub

## Folder Structure

```text
weather-study-planner/
├── README.md
├── docs/
│   └── architecture.md
├── weather-service/
│   ├── app.py
│   └── requirements.txt
├── user-service/
│   ├── app.py
│   └── requirements.txt
├── planner-service/
│   ├── app.py
│   └── requirements.txt
└── client/
    └── main.py
