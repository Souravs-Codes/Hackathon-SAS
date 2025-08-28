import face_recognition as fr
import cv2
import numpy as np
import csv
import os
from datetime import datetime

# Auto-generated Face Recognition Attendance System
# This script is automatically updated when new images are added
# Press 'q' to quit the webcam window

videocapture = cv2.VideoCapture(0)

# Resolve image paths relative to this repo's images folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(BASE_DIR, "images")

# Load and encode all reference face images

image_0 = fr.load_image_file(os.path.join(IMAGES_DIR, 'hars.jpg'))
encoding_0 = fr.face_encodings(image_0)[0]

image_1 = fr.load_image_file(os.path.join(IMAGES_DIR, 'my.jpg'))
encoding_1 = fr.face_encodings(image_1)[0]

image_2 = fr.load_image_file(os.path.join(IMAGES_DIR, 'Pi7_Tool_Passport photo.jpg'))
encoding_2 = fr.face_encodings(image_2)[0]

# Configure known faces
known_face_encodings = [encoding_0, encoding_1, encoding_2]
known_face_names = ['Hars', 'You', 'Pi7 Tool Passport Photo']

# Track attendance (copy of names to mark off)
students = known_face_names.copy()

face_locations = []
face_encodings = []
face_names = []
s = True

now = datetime.now()
current_date = now.strftime("%Y-%m-%d")

csv_path = os.path.join(BASE_DIR, current_date+".csv")
f = open(csv_path, "w+", newline='')
lnwrite = csv.writer(f)

print(f"[INFO] Face recognition system started with {len(known_face_names)} registered faces")
print(f"[INFO] Registered: {', '.join(known_face_names)}")
print(f"[INFO] Press 'q' in the webcam window to quit")

while True:
    ok, frame = videocapture.read()
    if not ok:
        print("[WARN] Cannot read from webcam.")
        break
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_small_frame = small_frame[:, :, ::-1]
    rgb_small_frame = np.ascontiguousarray(rgb_small_frame)
    
    if s:
        face_locations = fr.face_locations(rgb_small_frame)
        face_encodings = fr.face_encodings(rgb_small_frame, face_locations)
        face_names = []
        
        for face_encoding in face_encodings:
            matches = fr.compare_faces(known_face_encodings, face_encoding)
            name = ""
            face_distances = fr.face_distance(known_face_encodings, face_encoding)
            best_match_index = np.argmin(face_distances)
            if matches[best_match_index]:
                name = known_face_names[best_match_index]

            face_names.append(name)
            if name in known_face_names:
                if name in students:
                    students.remove(name)
                    print(f"[ATTENDANCE] {name} marked present")
                    print(f"[REMAINING] {students}")
                    current_time = datetime.now().strftime("%H-%M-%S")
                    lnwrite.writerow([name, current_time])

    cv2.imshow('attendance system', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

videocapture.release()
cv2.destroyAllWindows()
f.close()
print("[INFO] Face recognition system stopped")
