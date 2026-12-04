from django.db import models
from django.contrib.auth.models import User

class CustomUser(User):
    phone_number = models.CharField(max_length=20)
    photo = models.ImageField(upload_to='users/')
    bio = models.TextField()
    GENDER = (
        ('М', 'М'),
        ('Ж', 'Ж'),
        ('Unknown', 'Unknown')
    )
    gender = models.CharField(max_length=100, choices=GENDER)

    def __str__(self):
        return self.username