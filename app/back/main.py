import cv2
import os
from face_module import load_known_faces, recognize_faces

# Set the path to the data folder relative to this file
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

# Load known faces
known_encodings, known_names = load_known_faces(DATA_DIR)

# Open webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = recognize_faces(frame, known_encodings, known_names)
    
    # Draw rectangles and names
    for i, name in enumerate(results):
        # Just put text at the top-left of each detected face
        cv2.putText(frame, name, (10, 30 + i * 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Face Recognition", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
