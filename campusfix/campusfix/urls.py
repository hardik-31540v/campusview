from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from users.views import student_login
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', student_login, name='home'),

    path('admin/', admin.site.urls),

    # AUTH
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # APPS
    path('users/', include('users.urls')),
    path('issues/', include('issues.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
