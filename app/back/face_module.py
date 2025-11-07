import face_recognition
import os
import cv2
import numpy as np

def load_known_faces(data_path):
    """
    Loads all images in the data folder and encodes them.
    Returns: list of encodings, list of names
    """
    known_encodings = []
    known_names = []

    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Data folder not found: {data_path}")

    for file in os.listdir(data_path):
        if file.lower().endswith((".jpg", ".png")):
            img_path = os.path.join(data_path, file)
            image = face_recognition.load_image_file(img_path)
            encodings = face_recognition.face_encodings(image)
            if encodings:
                known_encodings.append(encodings[0])
                known_names.append(os.path.splitext(file)[0])
    return known_encodings, known_names


def recognize_faces(frame, known_encodings, known_names):
    """
    Detects faces in the given frame and compares with known faces.
    Returns: list of recognized names
    """
    face_locations = face_recognition.face_locations(frame)
    face_encodings = face_recognition.face_encodings(frame, face_locations)

    results = []
    for encoding in face_encodings:
        matches = face_recognition.compare_faces(known_encodings, encoding)
        name = "Unknown"
        if True in matches:
            first_match_index = matches.index(True)
            name = known_names[first_match_index]
        results.append(name)
    return results
