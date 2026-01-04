import torch
from TTS.api import TTS

# Get device
device = "cuda" if torch.cuda.is_available() else "cpu"

# List available 🐸TTS models
print(TTS().list_models())

# Init TTS
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(device)

# Run TTS
# ❗ Since this model is multi-lingual voice cloning model, we must set the target speaker_wav and language
# Text to speech list of amplitude values as output
#target_cloning_text  = "This is the voice cloning text to speech software generating voice in realtime"
#target_cloning_text  = "Hey don't raise your voice to me"
target_cloning_text  = "コーンさん、どうですか？"
path_wavfile = "/var/www/Tatsumaki_voice_2_edit.mp3"
wav = tts.tts(text=target_cloning_text, speaker_wav=path_wavfile, language="ja")
# Text to speech to a file
tts.tts_to_file(text=target_cloning_text, speaker_wav=path_wavfile, language="ja", file_path="output.wav")
