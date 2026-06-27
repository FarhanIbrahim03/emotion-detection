import cv2
from detector import analyze_frame
from drawer import draw_prediction

image_path = "images/test.jpg"

img = cv2.imread(image_path)

predictions = analyze_frame(img)

for prediction in predictions:
    img = draw_prediction(
        img,
        prediction["emotion"],
        prediction["confidence"],
        prediction["region"]
    )

cv2.imshow("Emotion Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()