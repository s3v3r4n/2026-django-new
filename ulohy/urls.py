from django.urls import path
from . import views

urlpatterns = [
    path('ahoj/', views.ahoj, name='ahoj' ), # views.index - index je názov funkcie vo views.py
    path("o_mne/", views.o_mne, name="o_mne"),
]