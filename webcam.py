import cv2
cap = cv2.VideoCapture('http://172.20.205.137/')

while True:
    ret, frame = cap.read()

    if not ret:
        print("Không đọc được webcam")
        break

    cv2.imshow("Webcam", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()