from ultralytics import YOLO
import cv2
from analytics import VehicleAnalytics
from database import save_vehicle, update_vehicle_direction
from color_detection import detect_vehicle_color

model = YOLO("yolov8n.pt")
analytics = VehicleAnalytics()

vehicle_classes = {
    2: "car",
    3: "motorcycle",
    5: "bus",
    7: "truck"
}

def track_vehicles(video_path):
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print("Cannot open video")
        return
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        height, width = frame.shape[:2]
        line_y = height // 2
        results = model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            classes=[2, 3, 5, 7],
            verbose=False
        )
        result = results[0]
        if result.boxes is not None and result.boxes.id is not None:
            boxes = result.boxes
            for box, track_id in zip(
                boxes,
                boxes.id.int().cpu().tolist()
            ):
                class_id = int(box.cls[0])
                vehicle_type = vehicle_classes.get(class_id)
                if vehicle_type is None:
                    continue
                x1, y1, x2, y2 = map(
                    int, box.xyxy[0].cpu().tolist()
                )
                center_y = (y1 + y2) // 2
                color = detect_vehicle_color(
                    frame, x1, y1, x2, y2
                )
                is_new = track_id not in analytics.counted_ids
                analytics.count_vehicle(track_id, vehicle_type)
                if is_new:
                    save_vehicle(
                        track_id,
                        vehicle_type,
                        color,
                        "Unknown"
                    )
                direction = analytics.check_line_crossing(
                    track_id,
                    center_y,
                    line_y
                )
                if direction:
                    update_vehicle_direction(track_id, direction)
                    print(f"Vehicle {track_id}: {direction}")
        # Draw virtual line
        cv2.line(
            frame,
            (0, line_y),
            (width, line_y),
            (255, 0, 0),
            2
        )
        counts = analytics.get_analytics()
        cv2.putText(
            frame,
            f"Total: {counts['total_vehicles']}",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )
        cv2.putText(
            frame,
            f"IN: {counts['in_count']}  OUT: {counts['out_count']}",
            (20, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )
        cv2.imshow("Vehicle Line Crossing Analytics", frame)
        if cv2.waitKey(30) & 0xFF == ord("q"):
            break
    print("Final Analytics:", analytics.get_analytics())
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    track_vehicles("../videos/traffic.mp4")