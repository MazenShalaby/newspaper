from django.urls import path
from .views import SignUpView, EditProfile
urlpatterns = [
    path("signup/", SignUpView.as_view(), name="signup"),
    path("edit-profile/", EditProfile.as_view(), name="edit-profile"),
]