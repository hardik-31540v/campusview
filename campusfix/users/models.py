from django.db import models
from django.contrib.auth.models import User

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    department = models.CharField(max_length=50)
    year = models.IntegerField()
    roll = models.CharField(max_length=20)
    batch = models.IntegerField()
    must_change_password = models.BooleanField(default=True)

    def __str__(self):
        return self.full_name
