import torch
from pyannote.audio.pipelines import SpeakerDiarization
from pyannote.audio import Model
import os

import os
from dotenv import load_dotenv
from pyannote.audio import Model, SpeakerDiarization

# Load environment variables from .env
load_dotenv()

# Get Hugging Face token from environment
HUGGINGFACE_TOKEN = os.getenv("HUGGINGFACE_TOKEN")

# Load the PyAnnote model using the token
model = Model.from_pretrained("pyannote/segmentation", use_auth_token=HUGGINGFACE_TOKEN)


pipeline = SpeakerDiarization(segmentation=model)


HYPER_PARAMETERS = {
    "segmentation": {"threshold": 0.5},  # Adjust as needed
    "clustering": {"method": "affinity_propagation"},
}


pipeline.instantiate(HYPER_PARAMETERS)

def diarize_audio(audio_path):
    """Perform speaker diarization and return labeled segments."""
    try:
        print(f"Processing file: {audio_path}")  # Debugging

        # Check if file exists
        if not os.path.exists(audio_path):
            print("Error: File not found")
            return "Error: File not found."

        
        diarization = pipeline(audio_path)

        output_text = ""
        for segment, _, speaker in diarization.itertracks(yield_label=True):
            start, end = segment.start, segment.end
            output_text += f"[{start:.2f}-{end:.2f}] Speaker {speaker}\n"

        print("Diarization Result:", output_text)  # Debugging
        return output_text

    except Exception as e:
        print(" Error in diarization:", str(e))
        return f"Error: {str(e)}"
