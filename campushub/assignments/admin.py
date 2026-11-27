from django.contrib import admin
from students.models import *
from courses.models import *
from assignments.models import *

# Register your models here.

admin.site.register(student_profile)
admin.site.register(course)
admin.site.register(assignment)