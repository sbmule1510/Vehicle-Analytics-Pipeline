# Real-Time Vehicle Analytics Pipeline

## Project Overview
The Real-Time Vehicle Analytics Pipeline is a computer vision project designed to detect, track, and analyze vehicles from traffic video footage.

The system identifies different vehicle types, estimates vehicle colors, tracks vehicles using unique IDs, and counts vehicles crossing a virtual line. The collected information is stored in a PostgreSQL database and displayed on a React-based dashboard.

## Technologies Used
- Python
- OpenCV
- YOLOv8
- ByteTrack
- Flask
- PostgreSQL
- React.js
- Vite
- HTML and CSS
- Git and GitHub

## Main Features
1. Vehicle Detection
2. Vehicle Classification
3. Vehicle Tracking with Unique IDs
4. Vehicle Color Detection
5. Line Crossing Detection
6. IN and OUT Vehicle Counting
7. PostgreSQL Data Storage
8. Flask REST API
9. Live Dashboard Auto Refresh
10. Vehicle Analytics and Recent Records

## Project Structure
```text
VehicleAnalytics/
├── backend/
│   ├── app.py
│   ├── detection.py
│   ├── tracking.py
│   ├── analytics.py
│   ├── database.py
│   └── color_detection.py
├── frontend/
├── videos/
├── models/
├── requirements.txt
└── README.md
```

## Installation

### Backend Setup

cd backend
pip install -r ../requirements.txt
python app.py

### Frontend Setup

cd frontend
npm install
npm run dev

### Vehicle Tracking
Open another terminal:

cd backend
python tracking.py

## Database
Database: PostgreSQL

Database Name: `vehicle_analytics`

Table Name: `vehicle_detections`

The database stores vehicle ID, vehicle type, color, timestamp, and direction.

## API Endpoints
- `/` – Backend status
- `/api/health` – Backend health check
- `/api/vehicles` – Vehicle detection records
- `/api/color-summary` – Vehicle color summary

## Dashboard
The React dashboard displays total vehicles, vehicle categories, IN/OUT counts, color breakdown, and recent vehicle records.

## Note
This implementation uses OpenCV, YOLOv8, and ByteTrack as an alternative computer vision stack. It does not currently implement the NVIDIA DeepStream SDK or a verified MediaMTX RTSP pipeline.

## Conclusion
This project demonstrates an end-to-end vehicle analytics workflow combining computer vision, object tracking, database storage, REST APIs, and a web dashboard.