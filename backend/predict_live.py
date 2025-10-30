import cv2
import mediapipe as mp
import joblib
import numpy as np

# 1. Load your trained model
model = joblib.load('model.joblib')

# 2. Initialize MediaPipe Hands and webcam
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=1, min_detection_confidence=0.5)
cap = cv2.VideoCapture(0)

# 3. Start the main loop
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Flip the frame horizontally for a later selfie-view display
    frame = cv2.flip(frame, 1)
    
    # Convert the BGR image to RGB
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Process the frame to find landmarks
    results = hands.process(frame_rgb)

    # 4. If landmarks are detected, make a prediction
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Extract and flatten landmark data (same as in your data processing script)
            landmarks = []
            for landmark in hand_landmarks.landmark:
                landmarks.extend([landmark.x, landmark.y, landmark.z])

            # Make a prediction
            prediction = model.predict([landmarks])
            predicted_char = prediction[0]

            # 5. Display the prediction on the frame
            cv2.putText(frame, str(predicted_char), (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 2, cv2.LINE_AA)

    # Show the frame
    cv2.imshow('Sign Language Recognition', frame)

    # Break the loop when 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
hands.close()