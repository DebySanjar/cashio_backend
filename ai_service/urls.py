from django.urls import path
from . import views

urlpatterns = [
    path('speech-to-category/', views.speech_to_category, name='speech-to-category'),
]
