# Face Recognition Attendance System

A real-time face recognition system that automatically tracks attendance using webcam input. The system recognizes pre-registered faces and logs attendance with timestamps to a CSV file.

## Features

- **Real-time Face Recognition**: Uses webcam to detect and recognize faces in real-time
- **Automatic Attendance Logging**: Records attendance with timestamps when recognized faces are detected
- **Automated Image Processing**: Automatically detects, cleans, and processes new images
- **Dynamic Face Registration**: Automatically updates recognition system when new images are added
- **File System Monitoring**: Watches the images folder for new additions
- **CSV Export**: Saves attendance data to dated CSV files for easy record keeping
- **Personal Recognition**: Currently configured to recognize the user's face
- **Easy Setup**: Simple configuration with automatic image processing

## Project Structure

```
Hackathon-SAS/
├── auto_face_recognition.py # 🚀 Main automated system (NEW!)
├── start_system.bat        # 🎯 Easy launcher for Windows (NEW!)
├── Face Recognition.py     # Auto-generated face recognition script
├── clean_images.py        # Image preprocessing utility
├── test file.py          # Test/utility script
├── images/               # Directory containing reference face images
│   └── my.jpg           # Your reference face image
├── images_clean/         # Processed/cleaned images (auto-generated)
│   └── my.jpg           # Cleaned version of your image
├── requirements.txt      # Python dependencies
├── README.md            # This documentation
└── 2025-08-28.csv       # Attendance log (generated daily)
```

## Prerequisites

- Python 3.11+ (tested with Python 3.13)
- Webcam/Camera access
- Windows OS (paths optimized for Windows)

## Installation

1. **Clone the repository**:
   ```powershell
   git clone https://github.com/Souravs-Codes/Hackathon-SAS.git
   cd Hackathon-SAS
   ```

2. **Create and activate virtual environment**:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. **Install required packages**:
   ```powershell
   pip install pillow numpy opencv-contrib-python dlib-bin face-recognition click face_recognition_models watchdog
   ```

   Or install from requirements.txt:
   ```powershell
   pip install -r requirements.txt
   ```

## Usage

### 🚀 Automated System (Recommended)

The easiest way to use the system is with the automated monitoring:

**Option 1: Using the Launcher (Windows)**
```powershell
start_system.bat
```

**Option 2: Using Python directly**
```powershell
python auto_face_recognition.py
```

**How it works:**
1. **Monitors the images folder** for new image files
2. **Automatically cleans** new images when detected
3. **Updates face recognition** system with all available images
4. **Starts attendance tracking** automatically
5. **Shows live feedback** in the console

**To add new people:**
- Simply drop new image files into the `images/` folder
- The system will automatically detect, process, and include them
- Face recognition will restart with the updated person list

### 📁 Manual Process (Alternative)

### 1. Add Your Reference Image

Place a clear photo of yourself in the `images/` directory and name it `my.jpg`. The system is currently configured to recognize this specific filename.

**Image Guidelines**:
- Use a clear, well-lit photo
- Face should be clearly visible and centered
- Avoid shadows or extreme angles
- Supported formats: JPG, JPEG, PNG, WEBP

### 2. Clean and Preprocess Images

Before running face recognition, process your reference image:

```powershell
python clean_images.py
```

This script:
- Converts images to RGB format
- Resizes images to 500x500 pixels
- Saves processed images as JPEG format in `images_clean/` directory

### 3. Run Face Recognition System

```powershell
python "Face Recognition.py"
```

**Controls**:
- The system opens a webcam window titled "attendance system"
- When faces are recognized, you'll see console output with names
- Attendance is logged automatically with timestamps
- Press `q` in the webcam window to quit
- Press `Ctrl+C` in the console to stop monitoring (automated system)

**Output**:
- Console shows real-time recognition: `[ATTENDANCE] Name marked present`
- Remaining people to be detected: `[REMAINING] [list]`
- Attendance saved to CSV: `[Name, Timestamp]`

## Configuration

### Adding People (Automated Way)

**Super Easy Method:**
1. **Drop image files** into the `images/` folder
2. **That's it!** The system will automatically:
   - Detect the new images
   - Clean and process them
   - Update the face recognition system
   - Restart with all people included

**Supported formats**: JPG, JPEG, PNG, WEBP
**Naming**: Files will be automatically named based on filename (e.g., `john_doe.jpg` → "John Doe")

### Adding People (Manual Way)

To add additional people to the recognition system:

1. **Add reference images**: Place clear photos in the `images/` directory
2. **Update the script**: Edit `Face Recognition.py` to include new people:

```python
# Add image loading for new person
my_image = fr.load_image_file(os.path.join(IMAGES_DIR, 'my.jpg'))
my_encoding = fr.face_encodings(my_image)[0]

new_person_image = fr.load_image_file(os.path.join(IMAGES_DIR, 'new_person.jpg'))
new_person_encoding = fr.face_encodings(new_person_image)[0]

# Add to known encodings and names
known_face_encodings = [my_encoding, new_person_encoding]
known_face_names = ['You', 'New Person Name']
```

### Current Configuration

The system automatically adapts to whatever images are in the `images/` folder:
- **Current images**: Dynamically loaded from `images/` directory
- **Auto-naming**: People are named based on their image filenames
- **Live updates**: Add images anytime and the system updates automatically

### Camera Settings

The system uses the default camera (index 0). To use a different camera:

```python
videocapture = cv2.VideoCapture(1)  # Change index for different camera
```

## Current Registered Individual

The system dynamically recognizes whoever has images in the `images/` folder:
- **Auto-detection**: All people with images in the folder are automatically registered
- **Live updates**: Add new images anytime to register more people
- **Smart naming**: People are named based on image filenames (e.g., "my.jpg" → "You")

The system can handle multiple people simultaneously - just add their images!

## Technical Details

### Libraries Used

- **face_recognition**: Main library for face detection and recognition
- **OpenCV (cv2)**: Computer vision operations and webcam handling
- **NumPy**: Numerical operations for image processing
- **Pillow (PIL)**: Image manipulation for preprocessing
- **dlib**: Machine learning library (face detection backend)
- **watchdog**: File system monitoring for automated image detection

### Recognition Process

1. **Capture Frame**: Get video frame from webcam
2. **Resize**: Scale down frame for faster processing (0.25x)
3. **Convert Color**: Convert BGR to RGB format
4. **Detect Faces**: Locate faces in the frame
5. **Extract Encodings**: Generate face encodings for detected faces
6. **Compare**: Match against known face encodings
7. **Identify**: Determine best match based on face distance
8. **Log Attendance**: Record attendance if person is recognized

### Performance Notes

- Frame processing is done at 1/4 resolution for speed
- Face recognition runs on every frame when `s=True`
- System tracks attendance to avoid duplicate entries for the same session
- Currently optimized for single-person recognition

## Troubleshooting

### Common Issues

1. **ModuleNotFoundError**: Ensure all packages are installed in the virtual environment
2. **Camera not found**: Check camera permissions and availability
3. **No faces detected**: Ensure good lighting and face visibility
4. **Recognition accuracy**: Use clear, well-lit reference images
5. **Face not recognized**: Ensure `my.jpg` contains a clear photo of your face

### Quick Setup Test

**Super Quick Start:**
1. Run `start_system.bat` (Windows) or `python auto_face_recognition.py`
2. Add image files to the `images/` folder
3. Watch the console - system will auto-detect and process new images
4. Face recognition starts automatically with all people

**Traditional Setup:**
1. Add your photo as `my.jpg` in the `images/` folder
2. Run `python clean_images.py`
3. Run `python "Face Recognition.py"`
4. Look at your webcam - you should see recognition output in the console

### Performance Optimization

- Ensure good lighting conditions
- Position camera at eye level
- Use high-quality reference images
- Minimize background distractions

## Output Files

- **Daily CSV files**: Named by date (YYYY-MM-DD.csv)
- **Cleaned images**: Stored in `images_clean/` directory
- **Console output**: Real-time recognition status and attendance logging
- **Recognition feedback**: Shows when "You" are detected and marked present

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is part of a hackathon submission. Please respect privacy and use responsibly.

## Acknowledgments

- Built using the excellent `face_recognition` library by Adam Geitgey
- OpenCV community for computer vision tools
- dlib library for machine learning capabilities

---

**Note**: This system is designed for educational and demonstration purposes. For production use, consider additional security measures, error handling, and privacy compliance.
