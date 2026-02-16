import face_recognition
import numpy as np

def get_face_embedding(image_path):
    image = face_recognition.load_image_file(image_path)
    encodings = face_recognition.face_encodings(image)

    if len(encodings) > 0:
        return encodings[0]  # first face
    return None


def is_same_face(embedding1, embedding2, threshold=0.6):
    distance = np.linalg.norm(embedding1 - embedding2)
    return distance < threshold
