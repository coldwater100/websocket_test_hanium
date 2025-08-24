import cv2

# 카메라 열기 (Video4Linux2 백엔드 사용)
cap = cv2.VideoCapture(0, cv2.CAP_V4L2)

# 열기 실패 시 종료
if not cap.isOpened():
    print("카메라 열기 실패")
    exit()

# 해상도와 FPS 설정 (카메라 지원 해상도에 맞게 조정 가능)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)
cap.set(cv2.CAP_PROP_FPS, 30)

# 저장용 비디오 설정 (압축 없는 MJPEG, .avi 파일)
fourcc = cv2.VideoWriter_fourcc(*'MJPG')
out = cv2.VideoWriter('output.avi', fourcc, 30.0, (1920, 1080))

while True:
    ret, frame = cap.read()
    if not ret:
        print("프레임을 읽지 못했습니다.")
        break

    out.write(frame)
    cv2.imshow('Camera Preview', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()

