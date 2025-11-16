from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import CustomUser

# Register your models here.


class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = CustomUser
    
    list_display = ["username", "email", "first_name", "last_name", "age", "phone", "is_staff"]
    
    add_fieldsets = UserAdmin.add_fieldsets + (("Extra Information", ({"fields": ("age", "phone", "profile_picture")})),)
    fieldsets = UserAdmin.fieldsets + (("Information", {"fields": ("age", "phone", "profile_picture")}),)

admin.site.register(CustomUser, CustomUserAdmin)