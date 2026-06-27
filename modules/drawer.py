import cv2


def draw_prediction(frame, emotion, confidence, region):

    x = region["x"]
    y = region["y"]
    w = region["w"]
    h = region["h"]

    cv2.rectangle(
        frame,
        (x, y),
        (x + w, y + h),
        (0, 255, 0),
        2
    )

    label = f"{emotion} ({confidence:.1f}%)"

    cv2.putText(
        frame,
        label,
        (x, y - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    return frame