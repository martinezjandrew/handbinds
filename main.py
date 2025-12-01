import cv2
import torch
from library.gesture_detector import DetectedGesture
import mediapipe as mp
from library.keybind_loader import load_keybinds
from library.model_loader import load_model
import keyboard

net, classes, mean, std, device = load_model()

# Mediapipe Hands
mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5,
)

detected_gesture = DetectedGesture()

# OpenCV camera
cap = cv2.VideoCapture(0)

frame_count = 0
process_every_n_frame = 2


keybinds = load_keybinds()

print("Keybinds loaded.")
print(keybinds.keys())

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1

    if frame_count % process_every_n_frame != 0:
        continue

    # Flip for mirror view
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb_frame)

    pred_labels = []

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Convert landmarks to array
            landmarks = []
            for lm in hand_landmarks.landmark:
                landmarks.extend([lm.x, lm.y])

            x_input = (
                torch.tensor(landmarks, dtype=torch.float32).unsqueeze(0).to(device)
            )

            # Predict gesture
            with torch.no_grad():
                output = net(x_input)
                pred_idx = torch.argmax(output, dim=1).item()
                pred_label = classes[pred_idx]

            pred_labels.append(pred_label)

    if pred_labels:
        gesture = ""

        if len(pred_labels) == 2 and pred_labels[0] != pred_labels[1]:
            pred_labels.sort()
            gesture = pred_labels[0] + "+" + pred_labels[1]
        else:
            gesture = pred_labels[0]

        winner = detected_gesture.add_prediction(gesture)
        if winner:
            print("GESTURE ELECTED:", winner)
            keybind = keybinds.get(winner, None)
            if keybind:
                print("\tPerforming action:", keybind)
                keyboard.press_and_release(keybind)
            else:
                print("Warning: No keybind set to detected gesture.")

    if cv2.waitKey(1) & 0xFF == 27:  # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()
