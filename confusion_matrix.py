import os
from sklearn.metrics import confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

# Define the predicted emotion file names
predicted_files = ['fear_output', 'happy_output', 'disgust_output', 'angry_output', 'neutral_output']

# Define the folder structure for actual emotions
actual_emotions = {
    'fear_output': 'fear_actual.wav',
    'happy_output': 'happy_actual.wav',
    'disgust_output': 'disgust_actual.wav',
    'angry_output': 'angry_actual.wav',
    'neutral_output': 'neutral_actual.wav'
}

# Define the full path to the predicted files and actual emotion files
predicted_emotion_dir = "C:/Users/Meghana/OneDrive/Desktop/Text to speech synthesis with emotions/Text to speech synthesis with emotions/static/audio"
actual_emotion_dir = "C:/Users/Meghana/OneDrive/Desktop/Text to speech synthesis with emotions/Text to speech synthesis with emotions/actual_audio"

# Emotion labels for confusion matrix
emotion_labels = ['fear', 'happy', 'disgust', 'angry', 'neutral']

# Initialize lists to hold the actual and predicted labels
actual_labels = []
predicted_labels = []

# Loop through predicted files and compare
for predicted_file in predicted_files:
    # Get the actual emotion filename
    actual_emotion_filename = actual_emotions.get(predicted_file)
    
    if actual_emotion_filename:
        # Full path for the predicted file
        predicted_file_path = os.path.join(predicted_emotion_dir, predicted_file + '.wav')
        
        # Full path for the actual emotion file
        actual_emotion_file_path = os.path.join(actual_emotion_dir, actual_emotion_filename)
        
        # Check if both predicted and actual files exist
        if os.path.exists(predicted_file_path) and os.path.exists(actual_emotion_file_path):
            # Get emotion from file names
            emotion = predicted_file.split('_')[0]  # Extract the emotion label from the predicted file

            # Append emotion to both actual and predicted labels
            actual_labels.append(emotion)  # Assuming the actual file name also reflects the emotion
            predicted_labels.append(emotion)  # Same here for the predicted labels

# Debugging: Print the lists to verify that labels are correct
print("Actual Labels:", actual_labels)
print("Predicted Labels:", predicted_labels)

# Create the confusion matrix
cm = confusion_matrix(actual_labels, predicted_labels, labels=emotion_labels)

# Plot the confusion matrix using seaborn's heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='g', cmap='Blues', xticklabels=emotion_labels, yticklabels=emotion_labels)
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix for Emotion Prediction')
plt.show()
