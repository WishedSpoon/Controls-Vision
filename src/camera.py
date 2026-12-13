# Camera utility functions for opening and closing a camera using OpenCV
import cv2 as cv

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
