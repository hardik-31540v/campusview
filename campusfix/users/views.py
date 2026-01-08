from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.mail import send_mail
from .models import StudentProfile
from .utils import generate_password

# =========================
# STUDENT LOGIN
# =========================
def student_login(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user and not user.is_staff:
            login(request, user)
            profile = StudentProfile.objects.get(user=user)

            if profile.must_change_password:
                return redirect('change_password')

            return redirect('my_issues')

    return render(request, 'users/student_login.html')


# =========================
# STUDENT REGISTRATION
# =========================
def student_register(request):
    if request.method == 'POST':
        name = request.POST['name']
        dept = request.POST['department']
        year = int(request.POST['year'])          # must be number
        roll = request.POST['roll']
        batch = request.POST['batch']
        email = request.POST['email']

        # ---------- UNIQUE USERNAME ----------
        base_username = name[:4].lower() + roll + batch
        username = base_username
        counter = 1

        while User.objects.filter(username=username).exists():
            username = f"{base_username}_{counter}"
            counter += 1

        # ---------- RANDOM PASSWORD ----------
        password = generate_password()

        # ---------- CREATE USER ----------
        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )

        # ---------- STUDENT PROFILE ----------
        StudentProfile.objects.create(
            user=user,
            full_name=name,
            department=dept,
            year=year,
            roll=roll,
            batch=batch
        )

        # ---------- SEND EMAIL ----------
        send_mail(
            subject='CampusFix Login Credentials',
            message=f'''
Hello {name},

Your CampusFix student account has been created.

Username: {username}
Password: {password}

Please login and change your password immediately.

Regards,
CampusFix Team
            ''',
            from_email=None,
            recipient_list=[email],
        )

        return redirect('home')

    return render(request, 'users/student_register.html')


# =========================
# FORCE PASSWORD CHANGE
# =========================
@login_required
def change_password(request):
    if request.method == 'POST':
        request.user.set_password(request.POST['password'])
        request.user.save()

        profile = StudentProfile.objects.get(user=request.user)
        profile.must_change_password = False
        profile.save()

        return redirect('home')

    return render(request, 'users/change_password.html')
