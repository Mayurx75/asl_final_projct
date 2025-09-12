import cv2
import numpy as np
from collections import deque
from tensorflow.keras.models import load_model
import sys

# Load your trained model
MODEL_PATH = "Models/asl_model_final.h5"
model = load_model(MODEL_PATH)

# Get model input size automatically
input_height, input_width = model.input_shape[1], model.input_shape[2]

# Class labels (A–Z)
classes = [chr(i) for i in range(65, 91)]

# Settings
CONF_THRESHOLD = 0.9        # higher minimum confidence for stability
SMOOTH_FRAMES = 7           # more frames for smoothing
recent_preds = deque(maxlen=SMOOTH_FRAMES)
last_char = ""
# Transient display state (show one stable character briefly, not continuous text)
display_char = None
display_countdown = 0  # frames remaining to show current character

def open_camera(preferred_index: int = 0):
    candidates = []
    # Try specific backends on Windows first
    for idx in range(preferred_index, preferred_index + 4):
        candidates.append((idx, cv2.CAP_DSHOW))  # DirectShow
        candidates.append((idx, cv2.CAP_MSMF))   # Media Foundation
        candidates.append((idx, cv2.CAP_ANY))    # Any backend

    for cam_index, backend in candidates:
        try:
            cap = cv2.VideoCapture(cam_index, backend)
            if cap is not None and cap.isOpened():
                return cap
            if cap is not None:
                cap.release()
        except Exception:
            continue
    return None

# Start webcam with robust fallback across backends/indices
cap = open_camera(0)
if cap is None:
    print("ERROR: Could not open any webcam. Ensure camera is connected and permissions are granted.")
    sys.exit(1)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.flip(frame, 1)

    # Region of Interest (ROI): centered square based on frame size
    h, w = frame.shape[:2]
    # Make ROI larger to capture more of the hand
    roi_size = int(min(w, h) * 0.5)
    x1 = (w - roi_size) // 2
    y1 = (h - roi_size) // 2
    x2 = x1 + roi_size
    y2 = y1 + roi_size
    roi = frame[y1:y2, x1:x2]

    try:
        # Preprocess ROI according to model input
        # Convert BGR to RGB to match common training preprocessing
        roi_rgb = cv2.cvtColor(roi, cv2.COLOR_BGR2RGB)
        # Light denoise to reduce sensor noise and improve model stability
        roi_rgb = cv2.GaussianBlur(roi_rgb, (3, 3), 0)
        img = cv2.resize(roi_rgb, (input_width, input_height))
        img = img.astype("float32") / 255.0
        img = np.expand_dims(img, axis=0)   # shape (1, h, w, 3)
    except Exception as e:
        print("Preprocessing error:", e)
        continue

    # Prediction
    preds = model.predict(img, verbose=0)
    pred_idx = np.argmax(preds)
    confidence = preds[0][pred_idx]

    # Safe lookup
    predicted_char = classes[pred_idx] if pred_idx < len(classes) else "?"

    # Apply smoothing / debouncing and transient display logic
    if confidence >= CONF_THRESHOLD:
        recent_preds.append(predicted_char)
        if (len(recent_preds) == SMOOTH_FRAMES and
            recent_preds.count(predicted_char) > (SMOOTH_FRAMES // 2)):
            if predicted_char != last_char and display_countdown == 0:
                # Show this character transiently
                display_char = predicted_char
                display_countdown = 30  # show for ~1 second at ~30 FPS
                last_char = predicted_char
    else:
        recent_preds.clear()
        # Allow new character once current display finished
        if display_countdown == 0:
            last_char = ""

    # Display results
    cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)
    # Draw prediction and transient character (no continuous text)
    cv2.putText(frame, f"Prediction: {predicted_char} ({confidence:.2f})",
                (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    if display_countdown > 0 and display_char is not None:
        cv2.putText(frame, display_char, (10, 90),
                    cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 0), 3)
        display_countdown -= 1

    cv2.imshow("ASL Recognition", frame)

    # ESC to quit
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
