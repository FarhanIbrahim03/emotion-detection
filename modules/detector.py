from deepface import DeepFace


def analyze_frame(frame):
    result = DeepFace.analyze(
        frame,
        actions=["emotion"],
        enforce_detection=False
    )

    predictions = []

    for person in result:
        emotion = person["dominant_emotion"]
        confidence = person["emotion"][emotion]
        region = person["region"]

        predictions.append(
            {
                "emotion": emotion,
                "confidence": confidence,
                "region": region
            }
        )

    return predictions