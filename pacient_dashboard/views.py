from django.shortcuts import render, redirect
from login.models import Patient

def pac_dashboard(request):
#take gets the user info
    if request.session.get('role') != 'patient':
        return redirect("login:login")

    patient_email = request.session.get('user_email')
    if not patient_email:
        return redirect("login:login")

    try:
        patient = Patient.objects.get(email=patient_email)
    except Patient.DoesNotExist:
        return redirect("login:login")

    return render(request, 'pacient.html', {'patient': patient})

def logout_view(request):
    request.session.flush()
    return redirect("login:login")
