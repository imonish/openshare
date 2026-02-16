import uuid
from django.db import models


class PhotoGroup(models.Model):
    """
    Group of related photos (event / cluster etc.)
    """
    group_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.group_id)


class Photo(models.Model):
    """
    Original uploaded photo
    """
    photo_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)

    group = models.ForeignKey(
        PhotoGroup,
        on_delete=models.CASCADE,
        related_name="photos",
        null=True,
        blank=True
    )

    image = models.ImageField(upload_to="photos/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.photo_id)


class Face(models.Model):
    """
    Each detected face inside a photo
    """
    face_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)

    photo = models.ForeignKey(
        Photo,
        on_delete=models.CASCADE,
        related_name="faces"
    )

    face_index = models.IntegerField()  # Face 1, Face 2, Face 3...

    face_image = models.ImageField(upload_to="faces/")

    # Used for clustering same person
    person_id = models.IntegerField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Face {self.face_index} of {self.photo.photo_id}"


class FaceEmbedding(models.Model):
    """
    Stores ML embedding vector for each face
    """
    face = models.OneToOneField(
        Face,
        on_delete=models.CASCADE,
        related_name="embedding"
    )

    encoding = models.BinaryField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Embedding of {self.face.face_id}"
