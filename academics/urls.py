from django.urls import path
from .views import *

urlpatterns = [
    # Attendance
    path("attendance/", attendance_list, name="attendance_list"),
    path("attendance/add/", attendance_add, name="attendance_add"),
    path("attendance/<int:pk>/edit/", attendance_edit, name="attendance_edit"),
    path("attendance/<int:pk>/delete/", attendance_delete, name="attendance_delete"),

    # Exams
    path("exams/", exam_list, name="exam_list"),
    path("exams/add/", exam_add, name="exam_add"),
    path("exams/<int:pk>/edit/", exam_edit, name="exam_edit"),
    path("exams/<int:pk>/delete/", exam_delete, name="exam_delete"),

    # Results
    path("results/", result_list, name="result_list"),
    path("results/add/", result_add, name="result_add"),
    path("results/<int:pk>/edit/", result_edit, name="result_edit"),
    path("results/<int:pk>/delete/", result_delete, name="result_delete"),
]
