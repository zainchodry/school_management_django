from django.urls import path
from .views import *

urlpatterns = [
    # Classes
    path("classes/", class_list, name="class_list"),
    path("classes/add/", class_create, name="class_add"),
    path("classes/<int:pk>/edit/", class_update, name="class_edit"),
    path("classes/<int:pk>/delete/", class_delete, name="class_delete"),

    # Sections
    path("sections/", section_list, name="section_list"),
    path("sections/add/", section_create, name="section_add"),
    path("sections/<int:pk>/edit/", section_update, name="section_edit"),
    path("sections/<int:pk>/delete/", section_delete, name="section_delete"),

    # Subjects
    path("subjects/", subject_list, name="subject_list"),
    path("subjects/add/", subject_create, name="subject_add"),
    path("subjects/<int:pk>/edit/", subject_update, name="subject_edit"),
    path("subjects/<int:pk>/delete/", subject_delete, name="subject_delete"),

    # Students
    path("students/", student_list, name="student_list"),
    path("students/add/", student_create, name="student_add"),
    path("students/<int:pk>/edit/", student_update, name="student_edit"),
    path("students/<int:pk>/delete/", student_delete, name="student_delete"),

    # Teachers
    path("teachers/", teacher_list, name="teacher_list"),
    path("teachers/add/", teacher_create, name="teacher_add"),
    path("teachers/<int:pk>/edit/", teacher_update, name="teacher_edit"),
    path("teachers/<int:pk>/delete/", teacher_delete, name="teacher_delete"),
]
