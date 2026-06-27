import cv2
from deepface import DeepFace

image_path = "images/test.jpg"

# Read image
img = cv2.imread(image_path)

# Run emotion analysis
result = DeepFace.analyze(
    img_path=image_path,
    actions=["emotion"]
)

person = result[0]

emotion = person["dominant_emotion"]
confidence = person["emotion"][emotion]

region = person["region"]

x = region["x"]
y = region["y"]
w = region["w"]
h = region["h"]

# Draw rectangle
cv2.rectangle(
    img,
    (x, y),
    (x + w, y + h),
    (0, 255, 0),
    2
)

label = f"{emotion} ({confidence:.1f}%)"

cv2.putText(
    img,
    label,
    (x, y - 10),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    (0, 255, 0),
    2
)

# Display image
cv2.imshow("Emotion Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()