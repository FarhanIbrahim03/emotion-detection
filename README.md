# Emotion Detection (Amotion Analysis System)

## Overview

This project is a real-time Emotion Analysis System built using Python, OpenCV, and DeepFace. It detects human facial emotions from both uploaded images and a live webcam feed. The system displays the detected emotion, confidence score, and supports multiple face detection.

---

## Features

- Emotion Detection
- Detects:
  - Happy
  - Sad
  - Neutral
  - Angry
  - Surprise
- Displays confidence score
- Real-time webcam analysis
- Image emotion analysis
- Multiple face detection
- Emotion trend counter (recent predictions)

---

## Technologies Used

- Python
- OpenCV
- DeepFace
- TensorFlow
- NumPy

---

## Project Structure

```
emotion_detection/
│
├── images/
│   └── test.jpg
│
├── modules/
│   ├── detector.py
│   ├── drawer.py
│   ├── image_mode.py
│   └── webcam.py
│
├── requirements.txt
└── README.md
```

---

## Results

- Detects facial emotions in real time.
- Displays bounding boxes around detected faces.
- Shows emotion labels with confidence scores.
- Supports multiple faces simultaneously.
- Maintains a simple emotion trend using recent predictions.


## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/emotion-detection.git
```

### 2. Navigate to the project folder

```bash
cd emotion-detection
```

### 3. Create a virtual environment

Windows

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows (PowerShell)

```bash
.venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Webcam Emotion Detector

```bash
python modules/webcam.py
```

### 7. Run Image Emotion Detection

```bash
python modules/image_mode.py
```

