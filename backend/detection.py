from ultralytics import YOLO
import cv2
model = YOLO("yolov8n.pt")

def detect_vehicles(video_path):
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print("Cannot open video")
        return
    vehicle_classes = {
        2: "Car",
        3: "Motorcycle",
        5: "Bus",
        7: "Truck"
    }
    print("Video Started Successfully!")
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Video Finished")
            break
        print("Processing Frame...")
        results = model(frame, verbose=False)
        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0])
                if class_id in vehicle_classes:
                    name = vehicle_classes[class_id]
                    confidence = float(box.conf[0])
                    x1, y1, x2, y2 = map(
                        int, box.xyxy[0]
                    )
                    cv2.rectangle(
                        frame,
                        (x1, y1),
                        (x2, y2),
                        (0, 255, 0),
                        3
                    )
                    cv2.putText(
                        frame,
                        f"{name} {confidence:.2f}",
                        (x1, max(y1 - 10, 20)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (0, 255, 0),
                        2
                    )
        cv2.imshow("YOLO Vehicle Detection", frame)
        if cv2.waitKey(30) & 0xFF == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    detect_vehicles("../videos/traffic.mp4")