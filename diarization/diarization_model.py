import torch
from pyannote.audio import Pipeline
import librosa
import soundfile as sf
import whisper
import os
from dotenv import load_dotenv
from pyannote.audio import Pipeline

# Load environment variables from .env
load_dotenv()

# Get Hugging Face token from environment
HUGGINGFACE_TOKEN = os.getenv("HUGGINGFACE_TOKEN")

# Load the speaker diarization pipeline using the token
pipeline = Pipeline.from_pretrained(
    "pyannote/speaker-diarization-3.1",
    use_auth_token=HUGGINGFACE_TOKEN
)

whisper_model = whisper.load_model("medium")  


def diarize_and_transcribe(audio_path):
    
    
    diarization = pipeline({"uri": "audio", "audio": audio_path})
    transcript = ""

    for turn, _, speaker in diarization.itertracks(yield_label=True):
        start_time = turn.start
        end_time = turn.end

        # Extract segment audio
        audio, sr = librosa.load(audio_path, sr=16000, offset=start_time, duration=end_time - start_time)
        temp_audio_path = "temp_audio.wav"
        sf.write(temp_audio_path, audio, sr)

        # Perform Whisper transcription
        result = whisper_model.transcribe(temp_audio_path, fp16=False, language="en")

        # Append speaker info and transcribed text
        transcript += f"[{start_time:.2f}-{end_time:.2f}] Speaker {speaker}: {result['text']}\n"

    return transcript





 
