from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
# Create your models here.

class CustomUser(AbstractUser):
    age = models.PositiveIntegerField(blank=True, null=True)
    profile_picture = models.ImageField(upload_to="profile_picture/", blank=True, null=True)
    phone = models.CharField(
        max_length=11,
        unique=True,
        blank=True,
        null=True,
        validators=[RegexValidator(regex=r'^\d{11}$', message='Phone number must be 11 digits')],
)