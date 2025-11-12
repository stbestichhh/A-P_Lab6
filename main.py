import cv2

# Load the face detection classifier
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Open UDP stream from FFmpeg
cap = cv2.VideoCapture("udp://127.0.0.1:5000")

if not cap.isOpened():
    print("Error: Could not open UDP stream.")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Stream disconnected or not receiving frames.")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    cv2.imshow("My Face (UDP Stream)", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
