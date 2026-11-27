from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class student_profile(models.Model):
    user=models.ForeignKey(User,null=True,blank=True,on_delete=models.CASCADE)
    phone_num=models.IntegerField()
    profile_pic=models.ImageField(upload_to='profile_pics/')
    created_at=models.DateTimeField()


