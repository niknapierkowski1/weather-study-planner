# Project Architecture

This project uses a microservice architecture.

## Services

- Weather Service: returns weather data
- User Service: stores user study preferences
- Planner Service: creates a study recommendation
- Client: sends a request and displays the final result

## Flow

Client → Planner Service → User Service + Weather Service → Recommendation

The Planner Service is the main logic service. It gets user preferences and weather data, then returns a study plan
