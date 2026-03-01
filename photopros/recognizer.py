import os
import pickle
import random
import face_recognition
import uuid
import numpy as np

from photopros.config import ENCODING_FILE, FACE_MATCH_THRESHOLD
from typing import Optional

class FaceRecognizer:

    def __init__(self):
        if os.path.exists(ENCODING_FILE):
            with open(ENCODING_FILE, "rb") as f:
                self.known_encodings = pickle.load(f)
        else:
            self.known_encodings = {}

    def encode_face(self, face_image: np.ndarray) -> Optional[np.ndarray]:
        encodings = face_recognition.face_encodings(face_image)
        return encodings[0] if encodings else None

    def is_duplicate(self, new_encoding):
        for stored_uid, stored_encoding in self.known_encodings.items():
            distance = face_recognition.face_distance(
                [stored_encoding], new_encoding
            )
            if distance[0] < FACE_MATCH_THRESHOLD:
                return stored_uid
        return None

    def save_encoding(self, uid, encoding):
        self.known_encodings[uid] = encoding
        with open(ENCODING_FILE, "wb") as f:
            pickle.dump(self.known_encodings, f)

    def generate_uid(self):
        while True:
            uid = uuid.uuid4().hex[:16]
            if uid not in self.known_encodings:
                return uid