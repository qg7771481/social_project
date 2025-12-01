from django import forms
from .models import Feedback


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['name', 'email', 'message']
        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "enter your name"}
            ),
            "email": forms.EmailInput(
                attrs={"class": "form-control", "placeholder": "enter your email"}
            ),
            "message": forms.Textarea(
                attrs={"class": "form-control", "placeholder": "enter your message", "rows": "4"}
            ),
        }
