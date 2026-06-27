import cv2

from detector import analyze_frame
from drawer import draw_prediction
from collections import Counter

emotion_history = []
MAX_HISTORY = 30

ANALYZE_EVERY = 5

cap = cv2.VideoCapture(0)

frame_count = 0

last_predictions = []
while True:

    ret, frame = cap.read()

    if not ret:
        print("Could not read webcam.")
        break

    frame_count += 1

    if frame_count % ANALYZE_EVERY == 0:
        try:
            last_predictions = analyze_frame(frame)
        except Exception as e:
            print(e)
    
    for prediction in last_predictions:
        emotion_history.append(prediction["emotion"])

    if len(emotion_history) > MAX_HISTORY:
        emotion_history.pop(0)

    for prediction in last_predictions:

        frame = draw_prediction(
            frame,
            prediction["emotion"],
            prediction["confidence"],
            prediction["region"]
        )

    if emotion_history:
        counts = Counter(emotion_history)

        y = 30

        for emotion, count in counts.items():
            cv2.putText(
                frame,
                f"{emotion}: {count}",
                (10, y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 0),
                2
            )

            y += 25
    cv2.imshow("Webcam", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()