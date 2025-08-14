from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Patient, Doctor, Address
from django.contrib.auth.hashers import make_password, check_password
from django.db import IntegrityError

def Login(request):
    """
    Single view for signup (center form) and login (modal).
    - Signup: presence of 'role' in POST indicates signup.
    - Login: presence of 'email' with no 'role' indicates login.
    """
    if request.method == "POST":

        if 'role' in request.POST:
            role = request.POST.get("role")
            first_name = request.POST.get("first_name", "").strip()
            last_name = request.POST.get("last_name", "").strip()
            username = request.POST.get("username", "").strip()
            email = request.POST.get("email", "").strip().lower()
            password = request.POST.get("password", "")
            confirm_password = request.POST.get("confirm_password", "")
            profile_picture = request.FILES.get("profile_picture")
            line1 = request.POST.get("address_line1", "").strip()
            city = request.POST.get("city", "").strip()
            state = request.POST.get("state", "").strip()
            pincode = request.POST.get("pincode", "").strip()

            if not (first_name and last_name and username and email and password and confirm_password):
                messages.error(request, "Please fill all required fields.")
                return render(request, "login.html")

            if password != confirm_password:
                messages.error(request, "Passwords do not match.")
                return render(request, "login.html")

            if Patient.objects.filter(email=email).exists() or Doctor.objects.filter(email=email).exists():
                messages.error(request, "Email already in use.")
                return render(request, "login.html")

            if Patient.objects.filter(username=username).exists() or Doctor.objects.filter(username=username).exists():
                messages.error(request, "Username already taken.")
                return render(request, "login.html")

            hashed_password = make_password(password)

            address = Address.objects.create(line1=line1, city=city, state=state, pincode=pincode)

            try:
                if role == "patient":
                    user = Patient.objects.create(
                        first_name=first_name,
                        last_name=last_name,
                        username=username,
                        email=email,
                        password=hashed_password,
                        profile_picture=profile_picture,
                        address=address
                    )
# session handeling
                    request.session['user_email'] = user.email
                    request.session['role'] = 'patient'
                    request.session.set_expiry(60 * 60 * 24)  # 1 day (dev)
                    print("DEBUG signup patient session:", request.session.get('user_email'))
                    return redirect("pacient_dashboard:pacient_dashboard")

                elif role == "doctor":
                    user = Doctor.objects.create(
                        first_name=first_name,
                        last_name=last_name,
                        username=username,
                        email=email,
                        password=hashed_password,
                        profile_picture=profile_picture,
                        address=address
                    )
                    request.session['user_email'] = user.email
                    request.session['role'] = 'doctor'
                    request.session.set_expiry(60 * 60 * 24)
                    print("DEBUG signup doctor session:", request.session.get('user_email'))
                    return redirect("doc_dashboard:doc_dashboard")

                else:
                    messages.error(request, "Invalid role selected.")
                    return render(request, "login.html")

            except IntegrityError as e:
#cleanup address if user creation failed and address was created
                address.delete()
                messages.error(request, "Something went wrong creating the user. Try again.")
                print("DB ERROR:", e)
                return render(request, "login.html")

#login part
        elif 'email' in request.POST:
            email = request.POST.get("email", "").strip().lower()
            password = request.POST.get("password", "")

            if not (email and password):
                messages.error(request, "Enter email and password.")
                return render(request, "login.html")

#check patient first
            try:
                patient = Patient.objects.get(email=email)
                if check_password(password, patient.password):
                    request.session['user_email'] = patient.email
                    request.session['role'] = 'patient'
                    request.session.set_expiry(60 * 60 * 24)
                    print("DEBUG login patient session:", request.session.get('user_email'))
                    return redirect("pacient_dashboard:pacient_dashboard")
            except Patient.DoesNotExist:
                pass

#check doctor
            try:
                doctor = Doctor.objects.get(email=email)
                if check_password(password, doctor.password):
                    request.session['user_email'] = doctor.email
                    request.session['role'] = 'doctor'
                    request.session.set_expiry(60 * 60 * 24)
                    print("DEBUG login doctor session:", request.session.get('user_email'))
                    return redirect("doc_dashboard:doc_dashboard")
            except Doctor.DoesNotExist:
                pass

#to handel invalid credentials
            messages.error(request, "Invalid credentials.")
            return render(request, "login.html")


    return render(request, "login.html")
