# Real-Time Vehicle Analytics Pipeline

## Project Overview
The Real-Time Vehicle Analytics Pipeline is a computer vision-based project developed as part of the Computer Vision Internship Assignment.

The project detects vehicles from video footage, tracks them, estimates their colors, counts vehicles crossing a virtual line, and stores detection records in a PostgreSQL database.

A React.js dashboard displays vehicle analytics in an easy-to-understand format.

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

## Key Features

- Real-time vehicle detection from video.
- Vehicle tracking using ByteTrack.
- Vehicle type identification.
- Basic vehicle color estimation.
- IN and OUT vehicle counting using a virtual line.
- Detection records stored in PostgreSQL.
- Flask API for backend communication.
- React.js dashboard with automatic data refresh.
- Vehicle analytics and detection history.

## Project Architecture

Video Input → OpenCV and YOLOv8 → ByteTrack Tracking → Vehicle Analytics → PostgreSQL Database → Flask API → React Dashboard

## Project Modules

**1. Vehicle Detection:** Detects vehicles using YOLOv8.

**2. Vehicle Tracking:** Tracks vehicles using ByteTrack and assigns tracking IDs.

**3. Color Detection:** Estimates vehicle colors using OpenCV and HSV-based color detection.

**4. Vehicle Counting:** Counts vehicles crossing the virtual line and identifies IN and OUT directions.

**5. Database:** Stores vehicle IDs, types, colors, timestamps, and directions in PostgreSQL.

**6. Backend:** Flask provides APIs to send vehicle analytics to the frontend.

**7. Frontend:** React.js displays vehicle statistics, color breakdown, IN/OUT counts, and detection records.

## Installation Requirements

- Python
- Node.js and npm
- PostgreSQL
- VS Code
- Git

## How to Run the Project

### 1. Start the Backend

Open the backend folder in the terminal.

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Run the Flask application using the appropriate application entry point:

```bash
python app.py
```

### 2. Start the Frontend

Open another terminal and navigate to the frontend folder.

Install dependencies:

```bash
npm install
```

Start the React application:

```bash
npm run dev
```

### 3. Database Setup

- Start PostgreSQL.
- Create the required database.
- Configure database connection details.
- Ensure the required vehicle detection table is available.

### 4. Run Vehicle Detection

Run the vehicle detection pipeline using the configured Python entry point and video input.

## Dashboard Information

The dashboard displays:

- Total vehicles
- Cars, buses, trucks, and motorcycles
- IN and OUT vehicle counts
- Estimated vehicle color breakdown
- Recent vehicle detection records
- Vehicle IDs and timestamps

## Important Implementation Note

This project currently uses Python, OpenCV, YOLOv8, and ByteTrack as its vehicle analytics pipeline.

The NVIDIA DeepStream pipeline and complete MediaMTX RTSP integration are not included in the verified implementation.

## Conclusion

This project demonstrates vehicle detection, tracking, color estimation, vehicle counting, database integration, and web-based analytics using computer vision and web technologies.
