from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
import os
from .forms import AudioUploadForm
from .diarization_model import diarize_and_transcribe

UPLOAD_DIR = "diarization/uploads/"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def home(request):
    return render(request, "home.html")

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})

def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("upload_audio")
    else:
        form = AuthenticationForm()
    return render(request, "registration/login.html", {"form": form})

def user_logout(request):
    logout(request)
    return redirect("login")

@login_required(login_url='login')
def upload_audio(request):
    if request.method == "POST":
        form = AudioUploadForm(request.POST, request.FILES)

        if form.is_valid():
            audio_file = request.FILES.get("audio")  # Avoid KeyError
            if not audio_file:
                return render(request, "index.html", {"error": "No file selected."})

            file_path = os.path.join(UPLOAD_DIR, audio_file.name)

            try:
                # Save the uploaded file
                with open(file_path, "wb") as f:
                    for chunk in audio_file.chunks():
                        f.write(chunk)

                # Perform diarization and transcription
                transcript = diarize_and_transcribe(file_path)

                # Format transcript for display
                transcript_lines = transcript.strip().split("\n")

                # Remove file after processing
                os.remove(file_path)

                return render(request, "index.html", {"transcript_lines": transcript_lines})

            except Exception as e:
                return render(request, "index.html", {"error": f"Error processing file: {str(e)}"})

        else:
            return render(request, "index.html", {"error": "Invalid form submission."})

    return render(request, "index.html", {"form": AudioUploadForm()})






