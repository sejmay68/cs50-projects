from ultralytics import YOLO
model = YOLO("yolov8n.pt")  # Loads a YOLOv8 model
model.info()  # Displays model information
