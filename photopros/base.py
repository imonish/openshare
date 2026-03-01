import os
import re

class ScanPhoto:

    def __init__(self, photo_path, uid, name):
        self.photo_path = photo_path
        self.uid = uid
        self.name = name

    def is_valid_photo(self):
        accepted_ext = ['.png', '.jpg', '.jpeg', '.webp']
        ext = os.path.splitext(self.photo_path)[1].lower()
        return ext in accepted_ext

    def is_valid_uid(self):
        return bool(re.fullmatch(r"\d{16}", self.uid))

    def folder_name(self):
        return f"{self.uid}_{self.name}"