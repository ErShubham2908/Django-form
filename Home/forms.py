from django import forms
from .models import Student

class StudentForm(forms.Form):
    stu_name = forms.CharField()
    stu_marks = forms.IntegerField()