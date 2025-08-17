from TTS.api import TTS

# Create an instance of TTS with a model name
tts = TTS(model_name="tts_models/en/ljspeech/tacotron2")  

# List available models
print(tts.list_models())
