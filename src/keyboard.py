import cv2 as cv
from ultralytics import YOLO

import camera

def main():
    model = YOLO("yolov8n.pt")
    webcam = 0
    
    cap = camera.open_camera(webcam)
    if cap is not None:
        while True:
            # Read a frame from the camera
            ret, frame = cap.read()
            if not ret:
                print("Error: Could not read frame.")
                break
            
            results = model(frame, conf = 0.5, classes=[66])
            annotated_frame = results[0].plot()
            
            cv.imshow("YOLOv8 + OpenCV Detection", annotated_frame)
            
            if cv.waitKey(1) & 0xFF == ord('q'):
                break
        
        # Close the camera and release resources
        cap = camera.close_camera(cap)
    

if __name__ == "__main__":
    main()