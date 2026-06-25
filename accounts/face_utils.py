from insightface.app import FaceAnalysis
import cv2
import numpy as np

app = FaceAnalysis(
    name='buffalo_l'
)

app.prepare(
    ctx_id=-1,
    det_size=(640, 640)
)
def get_face_embedding(image_path):

    image = cv2.imread(
        image_path
    )

    faces = app.get(image)

    if len(faces) == 0:
        return None, "No face found"

    if len(faces) > 1:
        return None, "Multiple faces found"

    embedding = faces[0].embedding

    return (
        embedding.tolist(),
        None
    )