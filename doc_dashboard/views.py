from django.shortcuts import render, redirect
from login.models import Doctor

def doc_dashboard(request):
#gets the user info
    if request.session.get('role') != 'doctor':
        return redirect("login:login")

    doctor_email = request.session.get('user_email')
    if not doctor_email:
        return redirect("login:login")

    try:
        doctor = Doctor.objects.get(email=doctor_email)
    except Doctor.DoesNotExist:
        return redirect("login:login")

    return render(request, 'doc.html', {'doctor': doctor})

def logout_view(request):
    request.session.flush()
    return redirect("login:login")
