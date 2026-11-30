# Gesture-Controlled Virtual Mouse

Control your computer's mouse with hand gestures detected by your webcam.

## Features
- Index finger: move the cursor
- Thumb-index pinch while another finger is raised: left click
- Index and middle fingers raised: right click
- Closed fist: click-and-hold drag
- START/STOP controls with camera and system status

## Tech stack
- Python and Flask backend
- PyAutoGUI for mouse control
- MediaPipe Hands (JavaScript) for real-time webcam hand tracking
- HTML, CSS and JavaScript frontend
- OpenCV and MediaPipe Python modules for the standalone hand-tracking utility

## Requirements
- Python 3.10 or 3.11 recommended
- Webcam and desktop environment
- Internet connection for MediaPipe JavaScript assets loaded from jsDelivr

## Setup

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Windows PowerShell
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run
From the repository root:
```bash
python -m app.main
```
Open http://127.0.0.1:5001 in your browser, allow camera access, then click START.

On macOS, allow camera access to your browser and grant Accessibility permission to the terminal/Python process if macOS blocks mouse control.

## Gesture guide

| Gesture | Action |
|---|---|
| Raise only the index finger | Move cursor |
| Pinch thumb and index while another finger is raised | Left click |
| Raise index and middle fingers only | Right click |
| Close your hand into a fist | Drag |
| Click STOP | Release held buttons and stop camera |

## Tests
Run from the repository root:
```bash
pytest -q
```
The tests cover gesture classification and mouse-controller behavior using mocks. They do not replace a live webcam and desktop test.

## Architecture note
The browser frontend performs hand tracking with MediaPipe JavaScript and sends recognized gestures to the Flask API. `app/hand_tracking.py` and `app/gesture_controller.py` are included as Python-side utilities; the browser workflow currently uses the JavaScript gesture detector.
