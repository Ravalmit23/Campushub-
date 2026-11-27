from django.db import models
from courses.models import *
from students.models import *
# Create your models here.

class assignment(models.Model):
    student=models.ForeignKey(student_profile,on_delete=models.CASCADE)
    course=models.ForeignKey(course,on_delete=models.CASCADE)
    title=models.CharField(max_length=50)
    description=models.TextField(max_length=50)
    assignments=models.FileField()
    due_date=models.DateField()
    status=models.CharField(max_length=20)
    created_at=models.DateTimeField()