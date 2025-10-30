# backend/process_dataset.py

import os
import cv2
import mediapipe as mp
import csv

# Path to the directory containing the raw image dataset
DATA_DIR = os.path.join('data', 'raw')

# Path for the output CSV file
OUTPUT_FILE = os.path.join('data', 'landmark_dataset.csv')

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

# We will process static images, so 'static_image_mode' is True.
# 'max_num_hands' is 1 because ISL alphabet signs are typically one-handed.
hands = mp_hands.Hands(static_image_mode=True, max_num_hands=1, min_detection_confidence=0.5)

print("Starting dataset processing...")

# Open the CSV file to write the landmark data
with open(OUTPUT_FILE, 'w', newline='') as f:
    writer = csv.writer(f)

    # Create the header row for the CSV file
    # It will contain 'label' followed by coordinates for 21 landmarks (x, y, z for each)
    header = ['label']
    for i in range(21):
        header.extend([f'x{i}', f'y{i}', f'z{i}'])
    writer.writerow(header)

    # Iterate through each sub-directory (each class label, e.g., 'A', 'B', '1')
    for label in os.listdir(DATA_DIR):
        label_dir = os.path.join(DATA_DIR, label)
        if not os.path.isdir(label_dir):
            continue

        print(f"Processing label: {label}")

        # Iterate through each image in the sub-directory
        for img_name in os.listdir(label_dir):
            img_path = os.path.join(label_dir, img_name)
            
            # Read the image
            img = cv2.imread(img_path)
            if img is None:
                print(f"Warning: Could not read image {img_path}")
                continue

            # Convert the BGR image to RGB as MediaPipe requires RGB
            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

            # Process the image to find hand landmarks
            results = hands.process(img_rgb)

            # Check if any hand landmarks were detected
            if results.multi_hand_landmarks:
                # We only consider the first hand detected
                hand_landmarks = results.multi_hand_landmarks[0]
                
                # Extract the (x, y, z) coordinates for each landmark
                row = [label]
                for landmark in hand_landmarks.landmark:
                    row.extend([landmark.x, landmark.y, landmark.z])
                
                # Write the labeled landmark data to the CSV file
                writer.writerow(row)

# Clean up
hands.close()
print(f"Processing complete! Data saved to {OUTPUT_FILE}")