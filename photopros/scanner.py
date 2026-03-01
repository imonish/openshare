import os
import cv2
import logging

from photopros.base import ScanPhoto
from photopros.extract import FaceExtractor
from photopros.recognizer import FaceRecognizer
from photopros.config import DATASET_DIR, THUMBNAIL_SIZE


# ✅ Professional Logging Configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class PhotoProcessor:

    def __init__(self, photo_path, uid=None, name="Person"):
        self.scan = ScanPhoto(photo_path, uid, name)
        self.extractor = FaceExtractor()
        self.recognizer = FaceRecognizer()

    def process(self):
        try:
            # ✅ Validate image
            if not self.scan.is_valid_photo():
                logging.error("Invalid image format")
                return

            # ✅ Detect face
            result = self.extractor.detect_face(self.scan.photo_path)

            if result is None:
                logging.warning("No face detected")
                return

            img, face = result

            # ✅ Generate face encoding
            encoding = self.recognizer.encode_face(face)

            if encoding is None:
                logging.warning("No face encoding generated")
                return

            # ✅ Check duplicate
            duplicate_uid = self.recognizer.is_duplicate(encoding)

            if duplicate_uid:
                logging.info(f"Duplicate person detected! UID: {duplicate_uid}")
                return

            # ✅ Generate new UID
            new_uid = self.recognizer.generate_uid()
            self.scan.uid = new_uid
            logging.info(f"New person detected. Generated UID: {new_uid}")

            # ✅ Create dataset folder using config
            folder = os.path.join(DATASET_DIR, self.scan.folder_name())
            os.makedirs(folder, exist_ok=True)

            # ✅ Save images
            cv2.imwrite(os.path.join(folder, "original.jpg"), img)
            cv2.imwrite(os.path.join(folder, "face.jpg"), face)

            thumbnail = cv2.resize(face, THUMBNAIL_SIZE)
            cv2.imwrite(os.path.join(folder, "thumbnail.jpg"), thumbnail)

            # ✅ Save encoding
            self.recognizer.save_encoding(self.scan.uid, encoding)

            logging.info("Processing Completed Successfully")

        except Exception as e:
            logging.exception(f"Unexpected error occurred: {str(e)}")