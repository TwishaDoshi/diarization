from django import forms
from .models import AudioFile

class AudioUploadForm(forms.ModelForm):
    """Form for uploading an audio file."""
    class Meta:
        model = AudioFile
        fields = ["audio"]  
