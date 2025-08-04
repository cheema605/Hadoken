from camera_feed import init_droidcam, get_frame, release_cam
import cv2
import pose_detector


def main():
    cap = init_droidcam(ip="192.168.1.100", index=1, usb=True)  # Replace with your IP
    detector = pose_detector.PoseDetector()

    while True:
        try:
            frame = get_frame(cap)
            frame, results = detector.detect(frame)
            cv2.imshow("Pose Detection Feed", frame)
        except RuntimeError as e:
            print(e)
            break

        if cv2.waitKey(1) == ord('q'):
            break

    release_cam(cap)


if __name__ == "__main__":
    main()