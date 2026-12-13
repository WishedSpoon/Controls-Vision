# Controls-Vision
OpenCV for ArUco Marker detection and planning of movement for rover based on visual information gathered from sensors.

#### Project Status
ArUco tags read and annotated, awaiting testing. Added function for pose estimation on detected ArUco tags - needs camera calibration to be used - must be calibrated per camera to be used.

Keyboard detection only detects the entire keyboard, needs a custom YOLO model for the individual keys.

Requires:
- OpenCV
- numpy
- ultralytics