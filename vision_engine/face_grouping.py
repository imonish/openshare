import face_recognition
import numpy as np
from vision_api.models import Face, FaceEmbedding

THRESHOLD = 0.5


def get_next_person_id():
    last_face = Face.objects.order_by("-person_id").first()
    if not last_face or not last_face.person_id:
        return 1
    return last_face.person_id + 1


def find_matching_person(new_encoding):
    all_embeddings = FaceEmbedding.objects.select_related("face").all()

    for emb in all_embeddings:
        stored_encoding = np.frombuffer(emb.embedding, dtype=np.float64)

        distance = face_recognition.face_distance(
            [stored_encoding],
            new_encoding
        )[0]

        if distance < THRESHOLD:
            return emb.face.person_id

    return None


def process_face(face_instance):
    """
    Generate embedding and assign person_id
    """

    image_path = face_instance.face_image.path
    image = face_recognition.load_image_file(image_path)

    encodings = face_recognition.face_encodings(image)

    if not encodings:
        return

    encoding = encodings[0]

    matched_person = find_matching_person(encoding)

    if matched_person:
        person_id = matched_person
    else:
        person_id = get_next_person_id()

    # Update Face
    face_instance.person_id = person_id
    face_instance.save()

    # Save embedding separately
    FaceEmbedding.objects.create(
        face=face_instance,
        embedding=encoding.tobytes()
    )
