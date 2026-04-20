from django.db import models

# Create your models here.
class Student(models.Model):
    stu_name = models.CharField(max_length=100, null=False, blank=False)
    stu_marks = models.IntegerField(null=False, blank=False)