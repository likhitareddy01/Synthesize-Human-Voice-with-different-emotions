import librosa
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import os

# Function to extract MFCC features from an audio file
def extract_features(file_path):
    # Load the audio file
    y, sr = librosa.load(file_path, sr=None)
    
    # Extract MFCC features (12 MFCCs)
    mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=12)
    
    # Take the mean of the MFCCs across time to get a single vector per audio
    mfccs_mean = np.mean(mfccs.T, axis=0)
    
    return mfccs_mean

# Emotion labels and corresponding audio files
emotion_labels = ['angry', 'happy', 'sad', 'fear', 'disgust', 'neutral']

# Path to the directory where the audio files are stored
emotion_dir = "C:/Users/Meghana/OneDrive/Desktop/Text to speech synthesis with emotions/Text to speech synthesis with emotions/static/audio"

# Load and prepare the model (assuming the model is already trained)
# If you have a trained model saved, you can load it like this:
# from joblib import load
# model = load('your_trained_model.joblib')

# Here, we are using a simple random forest for demonstration purposes
model = RandomForestClassifier(n_estimators=100)

# Assume your model has been trained with the features and labels from your dataset
# You should replace the training code with actual training steps
# Here is a dummy classifier training with a toy dataset for demonstration purposes
# (You can replace this with the actual training code you used earlier)

# Example dummy training (replace this with your actual training procedure)
X_dummy = np.random.rand(6, 12)  # Random data as dummy
y_dummy = emotion_labels  # Emotions
model.fit(X_dummy, y_dummy)

# Function to predict emotion for an audio file
def predict_emotion(file_path):
    features = extract_features(file_path)
    prediction = model.predict([features])
    return prediction[0]

# Test a list of audio files
test_files = ['angry_actual.wav', 'happy_actual.wav', 'sad_actual.wav', 'fear_actual.wav', 'disgust_actual.wav', 'neutral_actual.wav']  # Replace with your actual file names

# Loop through each file and predict the emotion
for file in test_files:
    file_path = os.path.join(emotion_dir, file)
    emotion = predict_emotion(file_path)
    print(f"Predicted emotion for {file}: {emotion}")
