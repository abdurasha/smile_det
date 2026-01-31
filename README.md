# Smile Meter 😊📷

This is my first computer vision project built with **OpenCV**.

The application detects a face and a smile in real time using a webcam and
displays an estimated smile percentage based on the detected smile size.

> ⚠️ This project is for learning purposes and demonstrates basic computer vision concepts.

---

## Features
- Real-time webcam processing
- Face detection using Haar Cascades
- Smile detection inside detected faces
- Smile percentage visualization
- Simple and clean OpenCV pipeline

---

## Technologies Used
- Python
- OpenCV (cv2)
- Haar Cascade Classifiers

---

## How It Works
1. The webcam captures video frames
2. Faces are detected in each frame
3. Smile detection is performed **only inside the face region**
4. Smile intensity is estimated based on the smile area relative to the face
5. The result is displayed on the screen in real time

---

## Installation

Install dependencies:
```bash
pip install opencv-python
