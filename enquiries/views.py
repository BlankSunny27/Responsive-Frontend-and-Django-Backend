
from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .models import Enquiry


def home(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        message = request.POST.get("message")

        Enquiry.objects.create(
            name=name,
            email=email,
            phone=phone,
            message=message
        )

        messages.success(request, "Your enquiry has been submitted successfully!")
        return redirect("home")

    return render(request, "enquiries/home.html")


def enquiry_api(request):
    enquiries = list(
        Enquiry.objects.values(
            "id",
            "name",
            "email",
            "phone",
            "message",
            "created_at"
        )
    )

    return JsonResponse({
        "status": "success",
        "count": len(enquiries),
        "enquiries": enquiries
    })
