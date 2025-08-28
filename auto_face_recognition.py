import os
import time
import subprocess
import sys
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import face_recognition as fr
from PIL import Image

class ImageHandler(FileSystemEventHandler):
    def __init__(self, images_dir, images_clean_dir, script_dir):
        self.images_dir = images_dir
        self.images_clean_dir = images_clean_dir
        self.script_dir = script_dir
        self.processed_files = set()
        
    def on_created(self, event):
        if not event.is_directory:
            file_path = event.src_path
            filename = os.path.basename(file_path)
            
            # Check if it's an image file
            image_extensions: tuple[str, ...] = ('.jpg', '.jpeg', '.png', '.webp')
            if filename.lower().endswith(image_extensions):
                print(f"[DETECTED] New image added: {filename}")
                time.sleep(1)  # Wait for file to be fully written
                self.process_new_image(file_path, filename)
    
    def process_new_image(self, file_path, filename):
        try:
            print(f"[PROCESSING] Cleaning image: {filename}")
            
            # Clean the image
            self.clean_image(file_path, filename)
            
            # Update face recognition script
            self.update_face_recognition_script()
            
            # Run the attendance system
            print(f"[STARTING] Face recognition system with updated images...")
            self.run_attendance_system()
            
        except Exception as e:
            print(f"[ERROR] Failed to process {filename}: {e}")
    
    def clean_image(self, file_path, filename):
        """Clean and standardize the image"""
        try:
            img = Image.open(file_path).convert("RGB")
            img = img.resize((500, 500))
            
            clean_filename = os.path.splitext(filename)[0] + ".jpg"
            save_path = os.path.join(self.images_clean_dir, clean_filename)
            
            img.save(save_path, "JPEG")
            print(f"[OK] Cleaned and saved: {save_path}")
            
        except Exception as e:
            print(f"[ERROR] Could not clean {filename}: {e}")
    
    def update_face_recognition_script(self):
        """Dynamically update the face recognition script with all available images"""
        try:
            # Get all image files in the images directory
            image_files = [f for f in os.listdir(self.images_dir) 
                          if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))]
            
            if not image_files:
                print("[WARNING] No images found to process")
                return
            
            # Generate face recognition code
            face_recognition_code = self.generate_face_recognition_code(image_files)
            
            # Write the updated script
            script_path = os.path.join(self.script_dir, "Face Recognition.py")
            with open(script_path, 'w') as f:
                f.write(face_recognition_code)
            
            print(f"[OK] Updated face recognition script with {len(image_files)} images")
            
        except Exception as e:
            print(f"[ERROR] Failed to update face recognition script: {e}")
    
    def generate_face_recognition_code(self, image_files):
        """Generate the complete face recognition script code"""
        
        # Header
        code = '''import face_recognition as fr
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
'''
        
        # Generate image loading code
        encodings_list = []
        names_list = []
        
        for i, image_file in enumerate(image_files):
            # Create a readable name from filename
            name = os.path.splitext(image_file)[0].replace('_', ' ').replace('-', ' ').title()
            if name.lower() == 'my':
                name = 'You'
            
            var_name = f"image_{i}"
            encoding_name = f"encoding_{i}"
            
            code += f'''
{var_name} = fr.load_image_file(os.path.join(IMAGES_DIR, '{image_file}'))
{encoding_name} = fr.face_encodings({var_name})[0]
'''
            encodings_list.append(encoding_name)
            names_list.append(f"'{name}'")
        
        # Generate known faces arrays
        code += f'''
# Configure known faces
known_face_encodings = [{', '.join(encodings_list)}]
known_face_names = [{', '.join(names_list)}]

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

print(f"[INFO] Face recognition system started with {{len(known_face_names)}} registered faces")
print(f"[INFO] Registered: {{', '.join(known_face_names)}}")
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
                    print(f"[ATTENDANCE] {{name}} marked present")
                    print(f"[REMAINING] {{students}}")
                    current_time = datetime.now().strftime("%H-%M-%S")
                    lnwrite.writerow([name, current_time])

    cv2.imshow('attendance system', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

videocapture.release()
cv2.destroyAllWindows()
f.close()
print("[INFO] Face recognition system stopped")
'''
        
        return code
    
    def run_attendance_system(self):
        """Run the face recognition attendance system"""
        try:
            script_path = os.path.join(self.script_dir, "Face Recognition.py")
            python_path = os.path.join(self.script_dir, ".venv", "Scripts", "python.exe")
            
            # Run the face recognition script
            subprocess.run([python_path, script_path], cwd=self.script_dir)
            
        except Exception as e:
            print(f"[ERROR] Failed to run attendance system: {e}")

def main():
    # Setup paths
    script_dir = os.path.dirname(os.path.abspath(__file__))
    images_dir = os.path.join(script_dir, "images")
    images_clean_dir = os.path.join(script_dir, "images_clean")
    
    # Ensure directories exist
    os.makedirs(images_dir, exist_ok=True)
    os.makedirs(images_clean_dir, exist_ok=True)
    
    print("=" * 60)
    print("🎥 AUTO FACE RECOGNITION ATTENDANCE SYSTEM")
    print("=" * 60)
    print(f"📁 Monitoring: {images_dir}")
    print(f"🧹 Clean output: {images_clean_dir}")
    print("📋 Instructions:")
    print("   1. Add image files (.jpg, .jpeg, .png, .webp) to the images folder")
    print("   2. System will automatically clean and process new images")
    print("   3. Face recognition will start automatically")
    print("   4. Press Ctrl+C to stop monitoring")
    print("=" * 60)
    
    # Process existing images first
    handler = ImageHandler(images_dir, images_clean_dir, script_dir)
    
    existing_images = [f for f in os.listdir(images_dir) 
                      if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))]
    
    if existing_images:
        print(f"[STARTUP] Found {len(existing_images)} existing images")
        
        # Clean all existing images
        for img_file in existing_images:
            img_path = os.path.join(images_dir, img_file)
            handler.clean_image(img_path, img_file)
        
        # Update and run face recognition
        handler.update_face_recognition_script()
        print("[STARTUP] Starting face recognition with existing images...")
        handler.run_attendance_system()
    else:
        print("[STARTUP] No existing images found. Waiting for new images...")
    
    # Setup file system monitoring
    observer = Observer()
    observer.schedule(handler, images_dir, recursive=False)
    observer.start()
    
    try:
        print("\n[MONITORING] Watching for new images... (Press Ctrl+C to stop)")
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n[STOPPING] Shutting down image monitor...")
        observer.stop()
    
    observer.join()
    print("[STOPPED] Image monitoring stopped")

if __name__ == "__main__":
    main()
