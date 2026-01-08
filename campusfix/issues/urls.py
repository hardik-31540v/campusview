from django.urls import path
from . import views

urlpatterns = [
    # =========================
    # STUDENT ROUTES
    # =========================
    path('report/', views.report_issue, name='report_issue'),
    path('my-issues/', views.my_issues, name='my_issues'),
    path('detail/<int:issue_id>/', views.issue_detail, name='issue_detail'),

    # =========================
    # ADMIN ROUTES
    # =========================
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/verify/<int:issue_id>/', views.verify_issue, name='verify_issue'),
    path('admin/assign/<int:issue_id>/', views.assign_technician, name='assign_technician'),
    path('admin/resolve/<int:issue_id>/', views.resolve_issue, name='resolve_issue'),
]
