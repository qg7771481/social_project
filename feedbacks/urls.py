from django.urls import path
from . import views


urlpatterns = [
    path('', views.create_feedback, name='create_feedback'),
]