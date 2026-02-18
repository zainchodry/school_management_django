from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import *
from .forms import *

def is_admin_or_teacher(user):
    return user.role in ["ADMIN", "TEACHER"]

# -------- ATTENDANCE --------
@login_required
@user_passes_test(is_admin_or_teacher)
def attendance_list(request):
    return render(request, "academics/attendance_list.html", {"items": Attendance.objects.all()})

@login_required
@user_passes_test(is_admin_or_teacher)
def attendance_add(request):
    form = AttendanceForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("attendance_list")
    return render(request, "academics/form.html", {"form": form})

@login_required
@user_passes_test(is_admin_or_teacher)
def attendance_edit(request, pk):
    obj = get_object_or_404(Attendance, pk=pk)
    form = AttendanceForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("attendance_list")
    return render(request, "academics/form.html", {"form": form})

@login_required
@user_passes_test(is_admin_or_teacher)
def attendance_delete(request, pk):
    get_object_or_404(Attendance, pk=pk).delete()
    return redirect("attendance_list")


# -------- EXAMS --------
@login_required
@user_passes_test(is_admin_or_teacher)
def exam_list(request):
    return render(request, "academics/exam_list.html", {"items": Exam.objects.all()})

@login_required
@user_passes_test(is_admin_or_teacher)
def exam_add(request):
    form = ExamForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("exam_list")
    return render(request, "academics/form.html", {"form": form})

@login_required
@user_passes_test(is_admin_or_teacher)
def exam_edit(request, pk):
    obj = get_object_or_404(Exam, pk=pk)
    form = ExamForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("exam_list")
    return render(request, "academics/form.html", {"form": form})

@login_required
@user_passes_test(is_admin_or_teacher)
def exam_delete(request, pk):
    get_object_or_404(Exam, pk=pk).delete()
    return redirect("exam_list")


# -------- RESULTS --------
@login_required
@user_passes_test(is_admin_or_teacher)
def result_list(request):
    return render(request, "academics/result_list.html", {"items": Result.objects.all()})

@login_required
@user_passes_test(is_admin_or_teacher)
def result_add(request):
    form = ResultForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("result_list")
    return render(request, "academics/form.html", {"form": form})

@login_required
@user_passes_test(is_admin_or_teacher)
def result_edit(request, pk):
    obj = get_object_or_404(Result, pk=pk)
    form = ResultForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("result_list")
    return render(request, "academics/form.html", {"form": form})

@login_required
@user_passes_test(is_admin_or_teacher)
def result_delete(request, pk):
    get_object_or_404(Result, pk=pk).delete()
    return redirect("result_list")
