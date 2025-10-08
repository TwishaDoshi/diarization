from django.urls import path
from django.contrib.auth import views as auth_views
from .views import home, register, user_login, user_logout, upload_audio
from django.urls import path, include
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path("", home, name="home"),
    path("register/", register, name="register"),
    path("login/", user_login, name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("upload/", upload_audio, name="upload_audio"),
    path("accounts/", include("django.contrib.auth.urls")),
]
