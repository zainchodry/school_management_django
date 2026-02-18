from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import *
from .forms import *

def is_admin(user):
    return user.role == "ADMIN"

# ----------- CLASSES -----------
@login_required
@user_passes_test(is_admin)
def class_list(request):
    return render(request, "core/class_list.html", {"classes": SchoolClass.objects.all()})

@login_required
@user_passes_test(is_admin)
def class_create(request):
    form = ClassForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("class_list")
    return render(request, "core/class_form.html", {"form": form})

@login_required
@user_passes_test(is_admin)
def class_update(request, pk):
    obj = get_object_or_404(SchoolClass, pk=pk)
    form = ClassForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("class_list")
    return render(request, "core/class_form.html", {"form": form})

@login_required
@user_passes_test(is_admin)
def class_delete(request, pk):
    get_object_or_404(SchoolClass, pk=pk).delete()
    return redirect("class_list")


# ----------- SECTIONS -----------
@login_required
@user_passes_test(is_admin)
def section_list(request):
    return render(request, "core/section_list.html", {"sections": Section.objects.all()})

@login_required
@user_passes_test(is_admin)
def section_create(request):
    form = SectionForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("section_list")
    return render(request, "core/section_form.html", {"form": form})

@login_required
@user_passes_test(is_admin)
def section_update(request, pk):
    obj = get_object_or_404(Section, pk=pk)
    form = SectionForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("section_list")
    return render(request, "core/section_form.html", {"form": form})

@login_required
@user_passes_test(is_admin)
def section_delete(request, pk):
    get_object_or_404(Section, pk=pk).delete()
    return redirect("section_list")


# ----------- SUBJECTS -----------
@login_required
@user_passes_test(is_admin)
def subject_list(request):
    return render(request, "core/subject_list.html", {"subjects": Subject.objects.all()})

@login_required
@user_passes_test(is_admin)
def subject_create(request):
    form = SubjectForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("subject_list")
    return render(request, "core/subject_form.html", {"form": form})

@login_required
@user_passes_test(is_admin)
def subject_update(request, pk):
    obj = get_object_or_404(Subject, pk=pk)
    form = SubjectForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("subject_list")
    return render(request, "core/subject_form.html", {"form": form})

@login_required
@user_passes_test(is_admin)
def subject_delete(request, pk):
    get_object_or_404(Subject, pk=pk).delete()
    return redirect("subject_list")


# ----------- STUDENTS -----------
@login_required
@user_passes_test(is_admin)
def student_list(request):
    return render(request, "core/student_list.html", {"students": Student.objects.all()})

@login_required
@user_passes_test(is_admin)
def student_create(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("student_list")
    return render(request, "core/student_form.html", {"form": form})

@login_required
@user_passes_test(is_admin)
def student_update(request, pk):
    obj = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("student_list")
    return render(request, "core/student_form.html", {"form": form})

@login_required
@user_passes_test(is_admin)
def student_delete(request, pk):
    get_object_or_404(Student, pk=pk).delete()
    return redirect("student_list")


# ----------- TEACHERS -----------
@login_required
@user_passes_test(is_admin)
def teacher_list(request):
    return render(request, "core/teacher_list.html", {"teachers": Teacher.objects.all()})

@login_required
@user_passes_test(is_admin)
def teacher_create(request):
    form = TeacherForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("teacher_list")
    return render(request, "core/teacher_form.html", {"form": form})

@login_required
@user_passes_test(is_admin)
def teacher_update(request, pk):
    obj = get_object_or_404(Teacher, pk=pk)
    form = TeacherForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("teacher_list")
    return render(request, "core/teacher_form.html", {"form": form})

@login_required
@user_passes_test(is_admin)
def teacher_delete(request, pk):
    get_object_or_404(Teacher, pk=pk).delete()
    return redirect("teacher_list")
