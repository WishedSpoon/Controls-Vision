import cv2 as cv
import cv2.aruco

def open_camera():
    cap = cv.VideoCapture(0)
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

if __name__ == "__main__":
    cap = open_camera()
    if cap is not None:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error: Could not read frame.")
                break
            cv.imshow("Camera", frame)
            if cv.waitKey(1) & 0xFF == ord('q'):
                break
        cap = close_camera(cap)