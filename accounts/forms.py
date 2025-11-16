from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import CustomUser

# create yoyr form here.


class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm):
        model = CustomUser
        fields = UserCreationForm.Meta.fields + ("username", "email", "first_name", "last_name","age", "phone", "profile_picture")
        

class CustomUserChangeForm(UserChangeForm):
    class Meta(UserChangeForm):
        model = CustomUser
        fields = UserCreationForm.Meta.fields + ("username", "email", "first_name", "last_name","age", "phone", "profile_picture")