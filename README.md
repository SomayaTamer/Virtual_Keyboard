# ⌨️ Virtual Gesture Keyboard

<p align="center">
  🚀 <strong>Live Demo:</strong>
  <a href="https://virtual-gesture-keyboard.streamlit.app/">
    <strong>Try the Virtual Gesture Keyboard</strong>
  </a>
  <br>
  🎥 <strong>Video Demo:</strong>
  <a href="docs/demo/demo.mp4">Watch the project walkthrough</a>
  <br>
  💻 <strong>Source Code:</strong>
  <a href="https://github.com/SomayaTamer/Virtual_Keyboard">GitHub Repository</a>
</p>

<p align="center">
  <strong>A real-time, touchless virtual keyboard powered by Computer Vision and Hand Gesture Recognition.</strong>
  <br>
  Type using hand movements — no physical keyboard required.
</p>

<p align="center">
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12">
  </a>
  <a href="https://opencv.org/">
    <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV">
  </a>
  <a href="https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker">
    <img src="https://img.shields.io/badge/MediaPipe-Hand%20Tracking-0097A7?style=for-the-badge&logo=google&logoColor=white" alt="MediaPipe">
  </a>
  <a href="https://streamlit.io/">
    <img src="https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  </a>
  <a href="https://github.com/whitphx/streamlit-webrtc">
    <img src="https://img.shields.io/badge/Streamlit--WebRTC-Real--Time%20Video-FF4B4B?style=for-the-badge&logo=webrtc&logoColor=white" alt="Streamlit WebRTC">
  </a>
  <a href="https://numpy.org/">
    <img src="https://img.shields.io/badge/NumPy-Numerical%20Computing-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy">
  </a>
  <a href="https://pandas.pydata.org/">
    <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas">
  </a>
  <a href="https://jupyter.org/">
    <img src="https://img.shields.io/badge/Jupyter-Notebooks-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter">
  </a>
</p>

<p align="center">
  <a href="https://virtual-gesture-keyboard.streamlit.app/">
    <img src="https://img.shields.io/badge/Live%20Demo-Try%20the%20Application-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Demo">
  </a>
  <a href="https://github.com/SomayaTamer/Virtual_Keyboard">
    <img src="https://img.shields.io/badge/GitHub-Source%20Code-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Repository">
  </a>
</p>

<p align="center">
  <strong>Move your index finger to select a key and pinch your fingers to type!</strong>
</p>

---

## 📌 Table of Contents

1. [Project Overview](#-project-overview)
2. [Project Objectives](#-project-objectives)
3. [How It Works](#-how-it-works)
4. [Features](#-features)
5. [Application Screenshots](#-application-screenshots)
6. [Technologies Used](#-technologies-used)
7. [System Architecture](#-system-architecture)
8. [Hand Tracking and Gesture Recognition](#-hand-tracking-and-gesture-recognition)
9. [Gesture Recognition Logic](#-gesture-recognition-logic)
10. [Project Structure](#-project-structure)
11. [Jupyter Notebook and Experiments](#-jupyter-notebook-and-experiments)
12. [Model Evaluation](#-model-evaluation)
13. [Installation and Setup](#-installation-and-setup)
14. [Running the Application](#-running-the-application)
15. [Deployment](#-deployment)
16. [Future Improvements](#-future-improvements)
17. [References](#-references)
18. [Demo](#-demo)
19. [Acknowledgments](#-acknowledgments)

---

## 📖 Project Overview

The **Virtual Gesture Keyboard** is a computer vision application that allows users to interact with a virtual QWERTY keyboard using hand gestures.

Instead of physically pressing keys, users control the keyboard through their webcam. The application tracks hand movements, identifies fingertip positions, and recognizes pinch gestures to simulate keyboard input.

The system combines:

- **MediaPipe:** Pretrained hand detection and landmark tracking.
- **OpenCV:** Image processing and real-time frame visualization.
- **Custom Gesture Recognition:** A rule-based pinch detection algorithm.
- **Streamlit:** An interactive web interface.
- **Streamlit-WebRTC:** Real-time webcam streaming.

A Jupyter Notebook is also included to document the experimentation, landmark analysis, preprocessing, threshold selection, and evaluation behind the final application.

## 🎯 Project Objectives

The main objectives of this project are to:

- Develop a real-time hand tracking system using computer vision.
- Detect and extract the 21 hand landmarks provided by MediaPipe.
- Identify fingertip positions for gesture-based interaction.
- Implement a custom pinch gesture recognition algorithm.
- Calculate the Euclidean distance between the thumb and index fingertips.
- Develop an interactive virtual QWERTY keyboard.
- Implement hover-based key selection and pinch-based typing.
- Provide real-time visual feedback through the webcam.
- Evaluate gesture recognition performance using sample images and classification metrics.
- Deploy the application using Streamlit Community Cloud.

---

## 🖥️ How It Works

The application follows a **Hover + Pinch** interaction mechanism.

1. The webcam captures the user's hand in real time.
2. MediaPipe detects the hand and extracts its 21 landmarks.
3. The system identifies the index fingertip (landmark 8) and thumb tip (landmark 4).
4. The index fingertip acts as the cursor and moves across the virtual keyboard.
5. The key underneath the index fingertip becomes highlighted.
6. The user brings the thumb and index finger together to perform a pinch gesture.
7. The gesture recognition algorithm detects the pinch and registers the hovered key.
8. The selected character is added to the typed text.
9. The user releases the pinch before selecting another key.

### Supported Keyboard Keys

| Key | Function |
|---|---|
| Letter keys | Insert the selected character |
| SPACE | Insert a space |
| BACKSPACE | Delete the last character |
| DELETE | Delete the last character |
| ENTER | Insert a new line |

**Key selection behavior:** A pinch transition registers a key only once per pinch action. The user must release the pinch before another key can be selected.

---

## ✨ Features

### Real-Time Hand Tracking

- Webcam-based hand detection using MediaPipe.
- Detection of 21 hand landmarks.
- Real-time hand landmark visualization.
- Tracking of the thumb and index fingertips.

### Custom Gesture Recognition

- Rule-based pinch gesture detection.
- Euclidean distance calculation between fingertips.
- Configurable pinch threshold.
- Real-time gesture classification.

### Interactive Virtual Keyboard

- Virtual QWERTY keyboard layout.
- Index-finger cursor positioning.
- Hover-based key highlighting.
- Pinch-based key selection.
- SPACE, BACKSPACE, DELETE, and ENTER functionality.

### Visual Feedback

- Mirrored webcam feed for natural interaction.
- Visual indicators around the thumb and index fingertips.
- Highlighted hovered key.
- Live gesture status.
- Real-time fingertip distance.
- Currently hovered key.
- Live typed-text preview.

### User Interface

- Streamlit-based web application.
- Custom CSS styling.
- Blue and sky-blue visual theme.
- Responsive page layout.
- Typed text displayed underneath the webcam.

---

## 🖼️ Application Screenshots

The screenshots below show the main stages of the user experience, from opening the application to typing with hand gestures.

<table>
  <tr>
    <td align="center" width="50%">
      <strong>01 · Home Screen</strong><br>
      <a href="docs/screenshots/01_home_screen.png">
        <img src="docs/screenshots/01_home_screen.png" alt="Virtual Gesture Keyboard home screen" width="100%">
      </a>
    </td>
    <td align="center" width="50%">
      <strong>02 · Camera Permission</strong><br>
      <a href="docs/screenshots/02_camera_permission.png">
        <img src="docs/screenshots/02_camera_permission.png" alt="Browser camera permission step" width="100%">
      </a>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <strong>03 · Hand Detection</strong><br>
      <a href="docs/screenshots/03_hand_detection.png">
        <img src="docs/screenshots/03_hand_detection.png" alt="Hand detection and landmark tracking" width="100%">
      </a>
    </td>
    <td align="center" width="50%">
      <strong>04 · Key Hover</strong><br>
      <a href="docs/screenshots/04_key_hover.png">
        <img src="docs/screenshots/04_key_hover.png" alt="Index fingertip hovering over a virtual keyboard key" width="100%">
      </a>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <strong>05 · Pinch Selection</strong><br>
      <a href="docs/screenshots/05_pinch_selection.png">
        <img src="docs/screenshots/05_pinch_selection.png" alt="Pinch gesture selecting a virtual keyboard key" width="100%">
      </a>
    </td>
    <td align="center" width="50%">
      <strong>06 · Typed Text</strong><br>
      <a href="docs/screenshots/06_typed_text.png">
        <img src="docs/screenshots/06_typed_text.png" alt="Text entered using the virtual gesture keyboard" width="100%">
      </a>
    </td>
  </tr>
</table>

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Main programming language |
| OpenCV | Image processing, frame manipulation, and visualization |
| MediaPipe | Pretrained hand detection and landmark tracking |
| NumPy | Numerical operations and coordinate calculations |
| Pandas | Landmark data handling and evaluation tables |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Confusion matrices and evaluation metrics |
| Streamlit | Interactive web application |
| Streamlit-WebRTC | Real-time webcam streaming |
| PyAV | Video frame processing |
| Threading | Shared application state synchronization |
| Jupyter Notebook | Experimentation and documentation |
| Git and GitHub | Version control and project hosting |
| Streamlit Community Cloud | Application deployment |

---

## 🏗️ System Architecture

The application is organized into separate modules to keep preprocessing, hand tracking, gesture recognition, and keyboard interaction independent and maintainable.

### Application Workflow

```text
                    Webcam Input
                         |
                         v
                  Video Frame Capture
                         |
                         v
                   Frame Preprocessing
                    (OpenCV / RGB)
                         |
                         v
                 MediaPipe Hand Tracking
                         |
                         v
                Extract 21 Hand Landmarks
                         |
                         v
              Identify Thumb and Index Tips
                    (Landmarks 4 and 8)
                         |
              +----------+----------+
              |                     |
              v                     v
       Index Finger Cursor    Thumb-Index Distance
           Position               Calculation
              |                     |
              v                     v
       Keyboard Hover         Gesture Recognition
              |                     |
              +----------+----------+
                         |
                         v
                   Pinch Detection
                         |
                         v
                 Register Selected Key
                         |
                         v
                   Update Typed Text
                         |
                         v
                Streamlit User Interface
```

### Architecture Diagram

A standalone version of the system architecture diagram is available in the repository:

<p align="center">
  <img src="docs/architecture/01_diagram.png" width="800" alt="System Architecture Diagram">
</p>

### Module Responsibilities

**1. `preprocess.py`**

Prepares incoming webcam frames before hand detection.

- Resizes frames to the configured dimensions.
- Converts images from BGR to RGB.
- Handles empty frames.

**2. `hand_tracking.py`**

Initializes and manages MediaPipe Hands.

- Initializes the pretrained hand tracking solution.
- Detects hands in incoming frames.
- Extracts hand landmarks.
- Draws hand connections and landmarks.

**3. `predict.py`**

Contains the custom gesture recognition logic.

- Calculates the distance between the thumb and index fingertips.
- Compares the distance against the pinch threshold.
- Returns the detected gesture and distance.

**4. `keyboard.py`**

Manages the virtual keyboard.

- Defines the QWERTY keyboard layout.
- Calculates key positions.
- Draws keyboard keys.
- Detects the key underneath the index fingertip.
- Highlights hovered keys.

**5. `app.py`**

Connects all modules into the final application.

- Configures Streamlit.
- Loads custom CSS.
- Captures and processes webcam frames.
- Coordinates hand tracking and gesture recognition.
- Handles keyboard interactions.
- Maintains typed text.
- Displays the application interface.

---

## ✋ Hand Tracking and Gesture Recognition

### MediaPipe Hand Tracking

The project uses Google's pretrained **MediaPipe Hands** solution to detect and track hand landmarks.

The model identifies **21 landmarks** representing important hand joints and fingertip positions.

Each landmark contains three coordinates:

- **X:** Horizontal position.
- **Y:** Vertical position.
- **Z:** Relative depth.

The X and Y coordinates are normalized relative to the image dimensions.

### Important Landmarks

| Landmark | ID | Purpose |
|---|---:|---|
| Thumb Tip | 4 | First point used for pinch detection |
| Index Finger Tip | 8 | Cursor position and second point used for pinch detection |

The remaining landmarks help visualize the hand structure and provide additional tracking information.

### MediaPipe Model Components

MediaPipe Hands uses two main model components:

1. **Palm Detection Model:** Locates the palm and identifies the hand region.
2. **Hand Landmark Model:** Estimates the 21 hand landmarks within the detected hand region.

The project uses the pretrained implementation rather than training these models from scratch.

**Original resources:**

- [Google MediaPipe Hand Landmarker Documentation](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker)
- [MediaPipe Hands Research Paper](https://arxiv.org/abs/2006.10214)
- [MediaPipe Hand Tracking Model Card](https://storage.googleapis.com/mediapipe-assets/Model%20Card%20Hand%20Tracking%20%28Lite_Full%29%20with%20Fairness%20Oct%202021.pdf)

---

## 🧠 Gesture Recognition Logic

This project does not train a separate deep learning classifier for gesture recognition.

Instead, it uses MediaPipe's pretrained hand tracking model to extract landmarks and implements a **custom rule-based recognition algorithm**.

### Euclidean Distance

The distance between the thumb tip and index fingertip is calculated using the Euclidean distance formula:

\[
d = \sqrt{(x_4-x_8)^2+(y_4-y_8)^2}
\]

Where:

- \(x_4, y_4\): Thumb tip coordinates.
- \(x_8, y_8\): Index fingertip coordinates.
- \(d\): Distance between the two fingertips.

### Classification Rules

The calculated distance is compared against a configurable pinch threshold.

| Condition | Classification |
|---|---|
| Distance below the threshold | Pinching |
| Distance greater than or equal to the threshold | Not Pinching |

The application currently uses a pinch threshold of **0.035**.

This threshold was selected through experimentation and live webcam testing.

### Why Use a Distance Threshold?

When the thumb and index finger move closer together, their Euclidean distance decreases.

This provides a simple and computationally efficient way to distinguish between an open-finger position and a pinch gesture, without needing to train a separate gesture classification model.

---

## 📁 Project Structure

```text
Virtual_Keyboard/
│
├── assets/
│   ├── image2.png
│   ├── image3.png
│   ├── open_hand_2.jfif
│   ├── open_hand_3.jfif
│   ├── pinch_hand_2.jfif
│   └── pinch_hand_3.webp
│
├── css/
│   └── style.css
│
├── docs/
│   ├── screenshots/
│   │   ├── 01_home_screen.png
│   │   ├── 02_camera_permission.png
│   │   ├── 03_hand_detection.png
│   │   ├── 04_key_hover.png
│   │   ├── 05_pinch_selection.png
│   │   └── 06_typed_text.png
│   │
│   ├── demo/
│   │   └── demo.mp4
│   │
│   └── architecture/
│       └── 01_diagram
│
├── model/
│   ├── __init__.py
│   ├── hand_tracking.py
│   ├── keyboard.py
│   ├── predict.py
│   └── preprocess.py
│
├── notebooks/
│   ├── MediaPipe_Notebook_Google_setupGuide/
│   │   └── hand_landmarker.ipynb
│   │
│   └── Virtual_Keyboard.ipynb
│
├── app.py
├── README.md
├── requirements.txt
├── packages.txt
└── .gitignore
```

### Folder Description

| Folder/File | Description |
|---|---|
| `assets/` | Sample open-hand and pinch-gesture images used for experimentation and testing |
| `css/` | Custom styling for the Streamlit application |
| `docs/` | Project documentation assets, screenshots, demo video, and architecture diagram |
| `docs/screenshots/` | Six application screenshots covering the main interaction flow |
| `docs/demo/` | Recorded application walkthrough (`demo.mp4`) |
| `docs/architecture/` | Standalone system architecture diagram |
| `model/` | Hand tracking, preprocessing, gesture recognition, and keyboard modules |
| `notebooks/` | Main experimentation notebook and MediaPipe setup guide |
| `app.py` | Main Streamlit application |
| `requirements.txt` | Python package dependencies |
| `packages.txt` | Linux system dependencies required by Streamlit Cloud |
| `.gitignore` | Excludes virtual environments and unnecessary generated files |

**Note:** The local virtual environment (`venv/`) is not committed to the repository.

---

## 📓 Jupyter Notebook and Experiments

The project includes a Jupyter Notebook documenting the development and experimentation process behind the final application.

### 1. Import Modules

Imports the libraries required for:

- Image processing.
- Hand tracking.
- Data analysis.
- Visualization.
- Gesture recognition.
- Evaluation.

### 2. Loading Data and Initializing the Pretrained Model

Initializes MediaPipe Hands and configures:

- Static image mode.
- Maximum number of hands.
- Model complexity.
- Minimum detection confidence.
- Minimum tracking confidence.

The project does not require a conventional training dataset because it uses a pretrained hand tracking model and real-time webcam frames.

### 3. Analysis and Visualization

Explores hand detection and the relationship between the thumb and index fingertips.

Includes:

- Image selection through webcam, file upload, or sample images.
- Hand detection and landmark visualization.
- Extraction of the 21 landmark coordinates.
- X-Y coordinate scatter plots.
- Z-coordinate visualization.
- Open-hand and pinch-gesture comparisons.
- Fingertip distance calculations.
- Pinch threshold selection.
- Gesture distance visualization.

### 4. Preprocessing

Explores the preprocessing steps required for consistent image handling.

Includes:

- Image resizing.
- Landmark coordinate extraction.
- Normalized coordinate analysis.
- Handling missing hand detections.
- Fingertip coordinate extraction.
- Preparing webcam frames for real-time processing.

MediaPipe already provides normalized landmark coordinates, so the project uses these directly for distance calculations.

### 5. Model Building

Implements the gesture recognition logic.

The notebook:

- Reuses the pretrained MediaPipe hand tracking model.
- Implements the baseline rule-based pinch classifier.
- Tests gesture recognition on individual images.
- Experiments with different pinch thresholds.
- Tests the recognition logic on six sample images.

### 6. Evaluation

Evaluates the recognition algorithm using:

- Confusion matrices.
- Accuracy.
- Precision.
- Recall.
- F1-score.

The notebook compares the original threshold of `0.1` against an updated experimental threshold of `0.07128257060001571`.

### 7. Model Export

Since the project uses MediaPipe's pretrained hand tracking model and a custom rule-based classifier, no custom model training checkpoints or weights need to be exported.

The gesture recognition logic is implemented directly in Python, while MediaPipe provides the pretrained hand tracking functionality.

---

## 📊 Model Evaluation

The initial gesture recognition system used a threshold of `0.1`.

During testing, some pinch images were incorrectly classified because their fingertip distances exceeded the original threshold.

The threshold was subsequently adjusted to `0.07128257060001571` for the notebook's six-image experiment.

### Experimental Results

| Metric | Original Threshold (`0.1`) | Updated Threshold (`0.07128257060001571`) |
|---|---:|---:|
| Accuracy | 66.67% | 100% |
| Correct Predictions | 4/6 | 6/6 |

The updated threshold improved classification performance on the six selected sample images.

**Important evaluation note:** These results represent a small experimental image set. The updated threshold was selected using the same images used for evaluation, so the 100% result should not be interpreted as proof of generalization to unseen hands or different environments.

Additional testing is needed to evaluate performance under different lighting conditions, camera distances, hand positions, and users.

### Threshold Configuration

The notebook's experimental threshold and the application's live webcam threshold are currently different.

| Component | Threshold |
|---|---:|
| Notebook experiment | `0.07128257060001571` |
| Streamlit application | `0.035` |

The application threshold was calibrated separately for live interaction. These values should not be treated as directly comparable without testing the same images and preprocessing pipeline.

---

## ⚙️ Installation and Setup

### Prerequisites

Before setting up the project, make sure you have:

- Python 3.12.
- Git.
- Visual Studio Code or another Python IDE.
- A webcam.
- An internet connection for installing dependencies.

### 1. Clone the Repository

```bash
git clone https://github.com/SomayaTamer/Virtual_Keyboard.git
```

Navigate to the project folder:

```bash
cd Virtual_Keyboard
```

### 2. Create a Virtual Environment

A virtual environment is recommended to isolate the project's dependencies.

```bash
py -3.12 -m venv venv
```

### 3. Activate the Virtual Environment

On Windows:

```bash
venv\Scripts\activate
```

### 4. Upgrade pip

```bash
python -m pip install --upgrade pip
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Register the Jupyter Kernel

To use the same virtual environment for the notebook:

```bash
python -m pip install ipykernel
python -m ipykernel install --user --name virtual-keyboard --display-name "Python (Virtual Keyboard)"
```

### 7. Select the Correct Kernel

In Visual Studio Code:

1. Open `notebooks/Virtual_Keyboard.ipynb`.
2. Click **Select Kernel**.
3. Choose **Python Environments**.
4. Select the interpreter inside the project's `venv` folder or choose `Python (Virtual Keyboard)`.
5. Confirm that the selected interpreter points to the project's virtual environment.

The notebook and Streamlit application can use the same virtual environment.

### Why Python 3.12?

During development, dependency conflicts were encountered involving MediaPipe, TensorFlow, Streamlit, and Protobuf.

For example:

- MediaPipe 0.10.21 requires Protobuf below version 5.
- TensorFlow 2.20.0 requires a newer Protobuf version.
- Some newer Streamlit versions also require Protobuf 5 or newer.
- MediaPipe 0.10.21 does not provide a compatible wheel for Python 3.14.

Using Python 3.12 and the pinned project dependencies helped establish a compatible environment for the final application.

**Note:** TensorFlow is not required by the final application. It is not used by the current gesture recognition implementation.

---

## ▶️ Running the Application

Make sure the virtual environment is activated.

From the project's root directory, run:

```bash
streamlit run app.py
```

Streamlit will start the application and open it in your default browser.

If the browser does not open automatically, navigate to:

```text
http://localhost:8501
```

### Using the Virtual Keyboard

1. Allow webcam access when prompted by the browser.
2. Position your hand in front of the webcam.
3. Move your index finger over the desired key.
4. Wait for the key to become highlighted.
5. Pinch your thumb and index finger to select the key.
6. Release the pinch before selecting another key.
7. Continue typing.
8. Use SPACE, BACKSPACE, DELETE, and ENTER when needed.
9. View your typed text underneath the webcam display.

---

## ☁️ Deployment

The application is deployed using **Streamlit Community Cloud**.

### Live Application

🚀 **[Virtual Gesture Keyboard – Try the Live Application](https://virtual-gesture-keyboard.streamlit.app/)**

### Deployment Configuration

| Setting | Value |
|---|---|
| Platform | Streamlit Community Cloud |
| Repository | `SomayaTamer/Virtual_Keyboard` |
| Branch | `main` |
| Main file | `app.py` |
| Python version | 3.12 |

### System Dependencies

The project includes a `packages.txt` file for Linux system dependencies required by OpenCV:

```text
libgl1
libglib2.0-0
```

These packages address missing system libraries that can prevent OpenCV from importing on Streamlit Cloud.

### Deployment Steps

1. Push the latest project changes to GitHub.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Create a new application.
4. Connect the GitHub repository.
5. Select the `main` branch.
6. Set the main file path to `app.py`.
7. Select Python 3.12 in Advanced Settings.
8. Deploy the application.

Streamlit Cloud installs the dependencies listed in `requirements.txt` and the system packages listed in `packages.txt`.

**Note:** Webcam access in the deployed application depends on browser permissions and the WebRTC connection.

---

## 🚀 Future Improvements

Although the current application uses a distance-based pinch recognition algorithm, several improvements could make the system more robust and flexible.

### 1. Advanced Hand Gesture Recognition Architecture

Explore a more advanced hand gesture recognition approach inspired by:

[Kinivi – Hand Gesture Recognition Using MediaPipe](https://github.com/kinivi/hand-gesture-recognition-mediapipe)

The repository demonstrates a MediaPipe-based hand gesture recognition architecture that can serve as inspiration for future experimentation.

The goal would be to explore a more advanced recognition pipeline using extracted hand landmark features and a trained gesture classification model, rather than relying exclusively on a manually selected distance threshold.

Possible future experiments include:

- Extracting hand landmark features.
- Preparing a labeled gesture dataset.
- Training a gesture classification model.
- Comparing the trained classifier against the current rule-based approach.
- Evaluating recognition accuracy across different users and hand positions.

This architecture is a future exploration and is **not currently implemented** in this project.

### 2. Improved Gesture Recognition

- Test additional gesture types.
- Improve pinch detection consistency.
- Explore adaptive thresholds.
- Reduce false key selections.
- Add gesture smoothing and temporal filtering.

### 3. Expanded Keyboard Functionality

- Add lowercase and uppercase modes.
- Add numbers and symbols.
- Add additional keyboard layouts.
- Add customizable keyboard sizes.
- Improve key interaction and selection feedback.

### 4. Improved User Experience

- Add a clear-text button.
- Add a gesture sensitivity setting.
- Improve webcam responsiveness.
- Add user calibration.
- Improve support for different lighting conditions and camera positions.

### 5. Performance Improvements

- Optimize frame preprocessing.
- Reduce unnecessary processing.
- Improve tracking stability.
- Explore more efficient gesture recognition architectures.

---

## 📚 References

The following resources were used for learning, implementation, and future exploration.

| Resource | Purpose |
|---|---|
| [Google MediaPipe](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker) | Hand detection and landmark tracking |
| [MediaPipe Hands Research Paper](https://arxiv.org/abs/2006.10214) | Understanding the hand tracking architecture |
| [MediaPipe Hand Tracking Model Card](https://storage.googleapis.com/mediapipe-assets/Model%20Card%20Hand%20Tracking%20%28Lite_Full%29%20with%20Fairness%20Oct%202021.pdf) | Model information |
| [Kinivi – Hand Gesture Recognition Using MediaPipe](https://github.com/kinivi/hand-gesture-recognition-mediapipe) | Inspiration for a more advanced future gesture recognition architecture |
| [OpenCV Documentation](https://docs.opencv.org/) | Image processing and computer vision |
| [Streamlit Documentation](https://docs.streamlit.io/) | Web application development |
| [Streamlit-WebRTC](https://github.com/whitphx/streamlit-webrtc) | Real-time webcam streaming |

---

## 🎥 Demo

The full walkthrough is included in the repository at `docs/demo/demo.mp4`. It demonstrates the complete interaction flow, from camera access and hand tracking to selecting keys and entering text.

<p align="center">
  <a href="docs/demo/demo.mp4">
    <img src="docs/screenshots/06_typed_text.png" alt="Click to open the Virtual Gesture Keyboard demonstration video" width="85%">
  </a>
  <br>
  <strong><a href="docs/demo/demo.mp4">▶ Watch the full demo video (MP4)</a></strong>
  <br>
  <em>Click the preview image or the link above to open the complete demonstration.</em>
</p>

### What the Demo Shows

1. Opening the application and allowing camera access.
2. Detecting the hand and tracking its landmarks.
3. Moving the index fingertip over the virtual keyboard.
4. Highlighting a hovered key.
5. Pinching to select and type a character.
6. Using keyboard controls such as SPACE and BACKSPACE.
7. Displaying the resulting typed text.

---

## 🙌 Acknowledgments

Special thanks to the developers and researchers behind:

- **Google MediaPipe** for the pretrained hand tracking solution.
- **OpenCV** for its computer vision tools.
- **Streamlit and Streamlit-WebRTC** for making real-time web interaction possible.
- **The open-source community** for the resources and inspiration used throughout development.

---

<p align="center">
  <strong>Developed as an AI/ML project exploring real-time computer vision, hand tracking, and gesture-based human-computer interaction.</strong>
</p>

<p align="center">
  ⌨️ <a href="https://virtual-gesture-keyboard.streamlit.app/"><strong>Try the Live Application</strong></a>
  &nbsp; | &nbsp;
  <a href="https://github.com/SomayaTamer/Virtual_Keyboard"><strong>View Source Code</strong></a>
</p>