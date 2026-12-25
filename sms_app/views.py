from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import SMSForm
from .sms_service import send_message
from .models import SMSLog

def send_sms(request):
    form = SMSForm(request.POST or None)
    if form.is_valid():
        phone = form.cleaned_data["phone"]
        message = form.cleaned_data["message"]
        ok, result = send_message(phone, message)
        SMSLog.objects.create(
            phone=phone,
            message=message,
            status="Submitted" if ok else "Failed",
        )
        if ok:
            messages.success(request, result)
            return redirect("send_sms")
        messages.error(request, result)

    logs = SMSLog.objects.order_by("-created")[:5]
    return render(request, "sms_app/send.html", {"form": form, "logs": logs})