import cv2

# Haar Cascade eye detector লোড করা
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

# ক্যামেরা চালু করা
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    eyes = eye_cascade.detectMultiScale(gray, 1.3, 5)

    # চোখ detect না হলে LED OFF
    if len(eyes) == 0:
        status_text = "LED OFF"
        color = (0, 0, 255)  # Red
    else:
        status_text = "LED ON"
        color = (0, 255, 0)  # Green

    # স্ক্রিনে টেক্সট দেখানো
    cv2.putText(frame, status_text, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, color, 3)

    # ভিডিও উইন্ডো দেখানো
    cv2.imshow('Eye Controlled LED Display', frame)

    # q চেপে বের হওয়া
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# ক্যামেরা বন্ধ
cap.release()
cv2.destroyAllWindows()
