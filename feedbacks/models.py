from django.contrib.auth import get_user_model
from django import forms
from django.db import models

class Feedback(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    message = models.TextField()
    created = models.DateTimeField(auto_now_add=True)



