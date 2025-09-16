from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('contact/', views.contact1, name='contact'),
    path('admin-login/', views.admin_login_view, name='admin_login'),
    path('student-login/', views.student_login, name='student_login'),
    path('signup-admin/', views.signup_admin, name='signup_admin'),
    # Add other URL patterns as needed
]
