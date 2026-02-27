from django.urls import path
from .views_ui import home

urlpatterns = [
    path("", home, name="home"),
]