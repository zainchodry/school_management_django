from django.urls import path
from .views import (
    register_view, change_password, forgot_password, reset_password,
    profile_view, profile_update,
    dashboard_redirect, admin_dashboard, teacher_dashboard, student_dashboard,logout
)
from .forms import LoginForm
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("login/", auth_views.LoginView.as_view(
        template_name='login.html',
        authentication_form=LoginForm,
        redirect_authenticated_user=True,
    ), name="login"),
    path("logout/", logout, name="logout"),
    path("register/", register_view, name="register"),
    path("change-password/", change_password, name="change_password"),
    path("forgot-password/", forgot_password, name="forgot_password"),
    path("reset/<str:token>/", reset_password, name="reset_password"),
    path("profile/", profile_view, name="profile"),
    path("profile/edit/", profile_update, name="profile_update"),

    path("dashboard/", dashboard_redirect, name="dashboard"),
    path("dashboard/admin/", admin_dashboard, name="admin_dashboard"),
    path("dashboard/teacher/", teacher_dashboard, name="teacher_dashboard"),
    path("dashboard/student/", student_dashboard, name="student_dashboard"),
]
