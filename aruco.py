import cv2 as cv
import cv2.aruco

def open_camera(camera):
    cap = cv.VideoCapture(camera)
    if not cap.isOpened():
        print("Error: Could not open camera.")
        return None
    return cap

def close_camera(cap):
    if cap is not None:
        cap.release()
        cv.destroyAllWindows()
        cap = None
    return cap

def detect_aruco_markers(frame):
    # Detect ArUco markers in the frame
    annotated_frame = frame.copy()
    aruco_dict = cv.aruco.getPredefinedDictionary(cv.aruco.DICT_4X4_50)
    parameters = cv.aruco.DetectorParameters()
    
    detector = 	cv.aruco.ArucoDetector(aruco_dict, parameters)
    
    tags, ids, rejected = detector.detectMarkers(annotated_frame)
    
    # Annotate the detected ArUco markers
    for marker_corner, marker_id in zip(tags, ids.flatten()):        
        top_left = (int(marker_corner[0][0][0]), int(marker_corner[0][0][1]))
        bottom_right = (int(marker_corner[0][2][0]), int(marker_corner[0][2][1]))
        
        cv.rectangle(annotated_frame, top_left, bottom_right, (0, 255, 0), 2)
        cv.putText(annotated_frame, f"ID: {marker_id}", (top_left[0], top_left[1] - 10), cv.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 0), 2)
    
    return annotated_frame


if __name__ == "__main__":
    # hard coding the current camera index to 0
    webcam = 0 
    
    cap = open_camera(webcam)
    if cap is not None:
        while True:
            # Read a frame from the camera
            ret, frame = cap.read()
            if not ret:
                print("Error: Could not read frame.")
                break
            
            # Detect ArUco markers in the frame
            annotated_frame = detect_aruco_markers(frame)
            
            cv.imshow("Camera", annotated_frame)
            
            if cv.waitKey(1) & 0xFF == ord('q'):
                break

        # Close the camera and release resources
        cap = close_camera(cap)