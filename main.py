import os
from photopros.scanner import PhotoProcessor

UPLOAD_FOLDER = "uploads"

for file in os.listdir(UPLOAD_FOLDER):

    image_path = os.path.join(UPLOAD_FOLDER, file)

    if not os.path.isfile(image_path):
        continue

    print(f"\nProcessing: {file}")

    # UID is None → it will be auto-generated
    processor = PhotoProcessor(
        image_path,
        uid=None,
        name="Person"
    )

    processor.process()