import cv2
import numpy as np
from typing import Optional, Tuple
class FaceExtractor:

    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )

    def detect_face(self, image_path: str) -> Optional[Tuple[np.ndarray, np.ndarray]]:
        img = cv2.imread(image_path)

        if img is None:
            return None

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)

        if len(faces) == 0:
            return None

        x, y, w, h = faces[0]
        face = img[y:y+h, x:x+w]

        return img, face