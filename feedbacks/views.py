from django.http.request import HttpRequest
from django.http.response import HttpResponse
from django.shortcuts import render

from .forms import FeedbackForm


def create_feedback(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = FeedbackForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            return render(
                request,
                template_name="feedbacks/create_feedback.html",
                context={"form": form},
            )
    else:
        form = FeedbackForm()

    return render(request, "feedbacks/create_feedback.html", context={"form": form})


