from django.db import models

# Create your models here.


class course(models.Model):
    course_name=models.CharField(max_length=50)
    course_code=models.IntegerField(default=1)
    description=models.CharField(max_length=50)
    creted_at=models.DateTimeField()
    