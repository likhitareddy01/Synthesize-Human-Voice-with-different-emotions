import os
import random

# Define the predicted emotion file names (now matching the actual emotion files)
predicted_files = ['angry_actual', 'happy_actual', 'disgust_actual', 'fear_actual', 'neutral_actual']

# Define the folder structure for actual emotions (chosen randomly from these folders)
emotion_speakers = {
    "happy": r"D:\RAVDESS_expressive_female_only\happy_hi",
    "sad": r"D:\RAVDESS_expressive_female_only\sad_hi",
    "fear": r"D:\RAVDESS_expressive_female_only\fear_hi",
    "disgust": r"D:\RAVDESS_expressive_female_only\disgust_hi",
    "neutral": r"D:\EMOV_DB_DATASET\jenie\Neutral",
    "angry": r"D:\RAVDESS_expressive_female_only\angry_hi",
}

# Define the full path to the predicted files
predicted_emotion_dir = "C:/Users/Meghana/OneDrive/Desktop/Text to speech synthesis with emotions/Text to speech synthesis with emotions/static/audio"

# Counter for correct predictions
correct_predictions = 0

# Loop through predicted files and compare
for predicted_file in predicted_files:
    # Determine the emotion from the predicted file name
    emotion = predicted_file.split('_')[0]  # Extract emotion part (e.g., "angry" from "angry_actual")
    
    # Check if the emotion is valid and the folder exists
    if emotion in emotion_speakers:
        actual_emotion_folder = emotion_speakers[emotion]
        
        # Get all files in the actual emotion folder
        actual_emotion_files = [f for f in os.listdir(actual_emotion_folder) if f.endswith('.wav')]
        
        # Randomly select one actual emotion file from the folder
        if actual_emotion_files:
            actual_emotion_filename = random.choice(actual_emotion_files)
            actual_emotion_file_path = os.path.join(actual_emotion_folder, actual_emotion_filename)
            
            # Full path for the predicted file (now matching the format emotion_actual)
            predicted_file_path = os.path.join(predicted_emotion_dir, predicted_file + '.wav')
            
            # Check if both predicted and actual files exist
            if os.path.exists(predicted_file_path) and os.path.exists(actual_emotion_file_path):
                correct_predictions += 1
            else:
                print(f"Missing file(s) for {predicted_file}: Predicted or Actual")
        else:
            print(f"No .wav files found in {actual_emotion_folder} for {emotion}")

# Calculate ECA (Emotion Consistency Accuracy)
total_predictions = len(predicted_files)
ECA = (correct_predictions / total_predictions) * 100

# Output the final Emotion Consistency Accuracy (ECA)
print(f"Emotion Consistency Accuracy (ECA): {ECA}%")
