import cv2 as cv
import cv2.aruco
import numpy as np

import camera

def estimate_pose(tags, frame, camera_matrix, dist_coeffs, marker_length):
    h = marker_length / 2
    # Corner order must match the detector's order: TL, TR, BR, BL
    obj_points = np.array([
        [-h,  h, 0],
        [ h,  h, 0],
        [ h, -h, 0],
        [-h, -h, 0],
    ], dtype=np.float32)

    for marker_corner in tags:
        img_points = np.asarray(marker_corner, dtype=np.float32).reshape(4, 2)

        ok, rvec, tvec = cv.solvePnP(
            obj_points, img_points, camera_matrix, dist_coeffs,
            flags=cv.SOLVEPNP_IPPE_SQUARE
        )
        if not ok:
            continue

        cv.drawFrameAxes(frame, camera_matrix, dist_coeffs, rvec, tvec, marker_length * 0.5)

    return frame
    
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
    
    # Estimate the pose of the detected ArUco markers 
    # needs camera_matrix, dist_coeffs - calculated by camera calibration
    '''
    annotated_frame = estimate_pose(tags, annotated_frame, camera_matrix, dist_coeffs, marker_length)
    '''
    
    return annotated_frame

def main():
    # hard coding the current camera index to 0
    webcam = 0 
    
    cap = camera.open_camera(webcam)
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
        cap = camera.close_camera(cap)
        

if __name__ == "__main__":
   main()