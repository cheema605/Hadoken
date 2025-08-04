import cv2

def init_droidcam(ip="192.168.1.100", port=4747, usb=False, index=1):
    url = f"http://{ip}:{port}/video"
    if not usb:
        cap = cv2.VideoCapture(url)
    else:
        cap = cv2.VideoCapture(index)
    if not cap.isOpened():
        raise RuntimeError(f"Failed to connect to DroidCam at {url}")
    return cap

def get_frame(cap):
    ret, frame = cap.read()
    if not ret:
        raise RuntimeError("Failed to grab frame")
    return frame

def release_cam(cap):
    cap.release()
    cv2.destroyAllWindows()
