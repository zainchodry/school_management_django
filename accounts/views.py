from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import (
    RegisterForm, ChangePasswordForm, ForgotPasswordForm,
    ResetPasswordForm, ProfileForm
)
from .models import User, Profile
from django.contrib import messages
from django.utils.crypto import get_random_string
from django.http import HttpResponseForbidden

from core.models import SchoolClass, Student, Teacher, Subject, Section
from academics.models import Attendance, Exam, Result
from fees.models import FeeStructure, StudentFee, Payment
from django.contrib.auth import logout as auth_logout

RESET_TOKENS = {}


def register_view(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! Please login.")
            return redirect("login")
    return render(request, 'accounts/register.html', {"form": form})


@login_required
def dashboard_redirect(request):
    """Redirect user to their role-specific dashboard."""
    role = request.user.role
    if role == "ADMIN":
        return redirect("admin_dashboard")
    elif role == "TEACHER":
        return redirect("teacher_dashboard")
    else:
        return redirect("student_dashboard")


@login_required
def admin_dashboard(request):
    if request.user.role != "ADMIN":
        return render(request, "403.html", status=403)

    context = {
        "total_students": Student.objects.count(),
        "total_teachers": Teacher.objects.count(),
        "total_classes": SchoolClass.objects.count(),
        "total_sections": Section.objects.count(),
        "total_subjects": Subject.objects.count(),
        "total_exams": Exam.objects.count(),
        "total_fees_collected": sum(
            sf.paid_amount for sf in StudentFee.objects.all()
        ),
        "total_fees_pending": sum(
            sf.balance for sf in StudentFee.objects.all()
        ),
        "recent_students": Student.objects.all().order_by("-id")[:5],
        "recent_payments": Payment.objects.all().order_by("-paid_at")[:5],
    }
    return render(request, "dashboards/admin_dashboard.html", context)


@login_required
def teacher_dashboard(request):
    if request.user.role != "TEACHER":
        return render(request, "403.html", status=403)

    context = {
        "total_attendance": Attendance.objects.count(),
        "total_exams": Exam.objects.count(),
        "total_results": Result.objects.count(),
        "recent_attendance": Attendance.objects.all().order_by("-id")[:10],
        "upcoming_exams": Exam.objects.all().order_by("-date")[:5],
        "recent_results": Result.objects.all().order_by("-id")[:10],
    }
    return render(request, "dashboards/teacher_dashboard.html", context)


@login_required
def student_dashboard(request):
    if request.user.role != "STUDENT":
        return render(request, "403.html", status=403)

    # Try to get student profile
    student = None
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        pass

    context = {"student": student}

    if student:
        total_attendance = Attendance.objects.filter(student=student).count()
        present_count = Attendance.objects.filter(student=student, is_present=True).count()
        context.update({
            "total_attendance": total_attendance,
            "present_count": present_count,
            "attendance_pct": round((present_count / total_attendance * 100), 1) if total_attendance > 0 else 0,
            "my_results": Result.objects.filter(student=student).order_by("-id")[:10],
            "my_fees": StudentFee.objects.filter(student=request.user),
        })

    return render(request, "dashboards/student_dashboard.html", context)


@login_required
def change_password(request):
    form = ChangePasswordForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        if not request.user.check_password(form.cleaned_data["old_password"]):
            form.add_error("old_password", "Current password is incorrect.")
        else:
            request.user.set_password(form.cleaned_data["new_password"])
            request.user.save()
            messages.success(request, "Password changed successfully!")
            return redirect("login")
    return render(request, "accounts/change_password.html", {"form": form})


def forgot_password(request):
    form = ForgotPasswordForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = User.objects.filter(email=form.cleaned_data["email"]).first()
        if user:
            token = get_random_string(20)
            RESET_TOKENS[token] = user.id
            return render(request, "accounts/reset_link.html", {"token": token})
        else:
            form.add_error("email", "No account found with this email.")
    return render(request, "accounts/forgot_password.html", {"form": form})


def reset_password(request, token):
    if token not in RESET_TOKENS:
        messages.error(request, "Invalid or expired reset link.")
        return redirect("login")

    form = ResetPasswordForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = User.objects.get(id=RESET_TOKENS[token])
        user.set_password(form.cleaned_data["new_password"])
        user.save()
        del RESET_TOKENS[token]
        messages.success(request, "Password reset successfully!")
        return redirect("login")

    return render(request, "accounts/reset_password.html", {"form": form})


@login_required
def profile_view(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    return render(request, "accounts/profile.html", {"profile": profile})


@login_required
def profile_update(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST or None, instance=profile)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Profile updated successfully!")
        return redirect("profile")
    return render(request, "accounts/profile_update.html", {"form": form})


def logout(request):
    auth_logout(request)
    messages.success(request, "You Logout Successfully")
    return redirect('login')