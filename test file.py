import face_recognition as fr
import cv2
import numpy as np
import csv
import os
from datetime import datetime
from PIL import Image


# ---------- Utility Function ----------
def load_rgb_image(path):
    """Load image in RGB format (uint8) for face_recognition"""
    img = cv2.imread(path)  # BGR format
    if img is None:
        raise ValueError(f"Could not load image from {path}")
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  # Convert BGR → RGB
    print(f"[INFO] Loaded {path}, shape={img.shape}, dtype={img.dtype}")
    return img


# ---------- Webcam Capture ----------
videocapture = cv2.VideoCapture(0)

# ---------- Load and Encode Known Faces ----------
known_face_encodings = []
known_face_names = []

# Example: Albert Einstein
einstein_image = load_rgb_image(
    "D:\\PYCHARM PROJECTS\\Hackathon SAS\\images\\Albert_Einstein_1947_converted.jpg"
)
einstein_encodings = fr.face_encodings(einstein_image)

if len(einstein_encodings) == 0:
    raise RuntimeError("No face found in Einstein image! Check image quality.")
else:
    known_face_encodings.append(einstein_encodings[0])
    known_face_names.append("Albert Einstein")

# (Repeat this block for Modi, Sourav, Hars...)


# ---------- Attendance Setup ----------
students = known_face_names.copy()
face_locations = []
face_encodings = []
face_names = []
s = True

now = datetime.now()
current_date = now.strftime("%Y-%m-%d")

f = open(current_date + ".csv", "w+", newline="")
lnwrite = csv.writer(f)


# ---------- Main Loop ----------
while True:
    ret, frame = videocapture.read()
    if not ret:
        print("[ERROR] Failed to capture frame from camera")
        break

    # Resize frame for faster processing
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_small_frame = small_frame[:, :, ::-1]  # BGR → RGB

    if s:
        # Detect faces
        face_locations = fr.face_locations(rgb_small_frame)
        face_encodings = fr.face_encodings(rgb_small_frame, face_locations)

        face_names = []
        for face_encoding in face_encodings:
            matches = fr.compare_faces(known_face_encodings, face_encoding)
            name = "Unknown"

            if len(matches) > 0:
                face_distances = fr.face_distance(known_face_encodings, face_encoding)
                best_match_index = np.argmin(face_distances)
                if matches[best_match_index]:
                    name = known_face_names[best_match_index]

            face_names.append(name)

            # Log attendance
            if name in known_face_names and name in students:
                students.remove(name)
                print(f"[INFO] {name} marked present")
                current_time = datetime.now().strftime("%H:%M:%S")
                lnwrite.writerow([name, current_time])

    # Show live video
    cv2.imshow("Attendance System", frame)

    # Quit on 'q'
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# ---------- Cleanup ----------
videocapture.release()
cv2.destroyAllWindows()
f.close()
