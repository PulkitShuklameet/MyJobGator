from django.contrib import admin
from .models import Signup, Login, contact

@admin.register(Signup)
class SignupAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'enrollmentno', 'branchname', 'Course')
    search_fields = ('name', 'email', 'enrollmentno')
    list_filter = ('Course', 'branchname', 'gender')

@admin.register(Login)
class LoginAdmin(admin.ModelAdmin):
    list_display = ('email', 'remember')
    search_fields = ('email',)

admin.site.register(contact)
