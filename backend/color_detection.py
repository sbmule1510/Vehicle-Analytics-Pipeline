import cv2
import numpy as np

def detect_vehicle_color(frame, x1, y1, x2, y2):
    height, width = frame.shape[:2]
    x1 = max(0, x1)
    y1 = max(0, y1)
    x2 = min(width, x2)
    y2 = min(height, y2)
    vehicle = frame[y1:y2, x1:x2]
    if vehicle.size == 0:
        return "Unknown"
    # Convert image to HSV
    hsv = cv2.cvtColor(vehicle, cv2.COLOR_BGR2HSV)
    h = np.median(hsv[:, :, 0])
    s = np.median(hsv[:, :, 1])
    v = np.median(hsv[:, :, 2])
    # Identify basic colors
    if v < 50:
        return "Black"
    elif s < 35:
        if v > 190:
            return "White"
        return "Gray"
    elif h < 10 or h > 170:
        return "Red"
    elif h < 22:
        return "Orange"
    elif h < 35:
        return "Yellow"
    elif h < 85:
        return "Green"
    elif h < 130:
        return "Blue"
    elif h < 170:
        return "Purple"
    return "Unknown"