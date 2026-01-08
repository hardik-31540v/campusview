from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.student_register, name='student_register'),
    path('change-password/', views.change_password, name='change_password'),
]
