from transformers import Wav2Vec2ForSequenceClassification, Wav2Vec2Processor
import torch
import torchaudio
import os

# Load the fine-tuned model and processor
model_name = "Yassmen/Wav2Vec2_Fine_tuned_on_CremaD_Speech_Emotion_Recognition"
model = Wav2Vec2ForSequenceClassification.from_pretrained(model_name)
processor = Wav2Vec2Processor.from_pretrained(model_name)
id2label = model.config.id2label

# Define your files and their intended emotion labels
intended_emotions = {
    "Happy.wav": "happy",
    "Sad.wav": "sad",
    "Anger.wav": "angry",
    "Neutral.wav": "neutral",
    "Disgust.wav": "disgust",
    "Fear.wav": "fear"
}

folder_path = r"C:\Users\Meghana\OneDrive\Desktop\Text to speech synthesis with emotions\Text to speech synthesis with emotions\static\audio"

correct = 0
total = len(intended_emotions)

for file_name, expected_emotion in intended_emotions.items():
    file_path = os.path.join(folder_path, file_name)

    try:
        waveform, sample_rate = torchaudio.load(file_path)

        if sample_rate != 16000:
            resampler = torchaudio.transforms.Resample(orig_freq=sample_rate, new_freq=16000)
            waveform = resampler(waveform)

        # Process the audio file
        inputs = processor(waveform.squeeze(), sampling_rate=16000, return_tensors="pt")

        # Predict emotion
        with torch.no_grad():
            logits = model(**inputs).logits
            predicted_id = torch.argmax(logits, dim=-1).item()
            predicted_emotion = id2label[predicted_id]

        print(f"{file_name}: Expected = {expected_emotion}, Predicted = {predicted_emotion}")

        if predicted_emotion.lower() == expected_emotion.lower():
            correct += 1

    except Exception as e:
        print(f"Error processing {file_name}: {e}")

accuracy = (correct / total) * 100
print(f"\nOverall Accuracy: {accuracy:.2f}%")
