from django.urls import path
from . import views

urlpatterns = [
    path('', views.fee_dashboard, name='fee_dashboard'),

    path('structures/', views.fee_structure_list, name='fee_structure_list'),
    path('structures/create/', views.fee_structure_create, name='fee_structure_create'),

    path('student-fees/', views.student_fee_list, name='student_fee_list'),
    path('student-fees/create/', views.student_fee_create, name='student_fee_create'),

    path('pay/<int:pk>/', views.make_payment, name='make_payment'),
]
