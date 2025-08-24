import serial
import time
import threading

# 시리얼 포트 설정
ser = serial.Serial('/dev/ttyACM0', 9600, timeout=1)
time.sleep(2)  # 아두이노 리셋 대기 시간

def read_from_arduino():
    """아두이노로부터 센서 데이터 및 응답 수신"""
    while True:
        try:
            if ser.in_waiting > 0:
                line = ser.readline().decode('utf-8').strip()
                if line:
                    print(f"[Arduino] {line}")
        except Exception as e:
            print(f"읽기 오류: {e}")
            break

def write_to_arduino():
    """사용자 입력을 아두이노로 전송"""
    print("명령어 입력 형식:")
    print("  DIR:0  → 모터 반시계방향")
    print("  DIR:1  → 모터 시계방향")
    print("  500    → 모터 딜레이(ms)")
    print("-----------------------------")

    while True:
        try:
            cmd = input(">> ").strip()
            if cmd:  # 빈 문자열 아니면 전송
                ser.write((cmd + '\n').encode('utf-8'))
        except Exception as e:
            print(f"쓰기 오류: {e}")
            break

# 백그라운드로 수신 쓰레드 시작
threading.Thread(target=read_from_arduino, daemon=True).start()

# 사용자 입력 루프
write_to_arduino()
