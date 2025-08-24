import cv2
import time
from datetime import datetime

# GStreamer 파이프라인으로 IMX708 연결
gst_pipeline = (
    "nvarguscamerasrc ! "
    "video/x-raw(memory:NVMM), width=1280, height=720, format=NV12, framerate=30/1 ! "
    "nvvidconv ! video/x-raw, format=BGRx ! "
    "videoconvert ! video/x-raw, format=BGR ! appsink"
)

cap = cv2.VideoCapture(gst_pipeline, cv2.CAP_GSTREAMER)

if not cap.isOpened():
    print("카메라 열기 실패")
    exit()

for i in range(3):
    ret, frame = cap.read()
    if not ret:
        print("카메라 캡처 실패")
        continue

    now = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"photo_raw_{now}.jpg"
    cv2.imwrite(filename, frame)
    print(f"[{i+1}] {filename} 저장 완료")

    time.sleep(5)

cap.release()
print("촬영 종료")

