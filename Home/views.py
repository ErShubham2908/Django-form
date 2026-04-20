from django.shortcuts import render
from django.http import HttpResponse
from .forms import StudentForm
from .models import Student

# Create your views here.

def home(request):
    return HttpResponse('<h1>Hello, This is Home Page</h1>')

def studentForm(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['stu_name']
            marks = form.cleaned_data['stu_marks']

            stu = Student.objects.create(stu_name = name, stu_marks = marks)
            stu.save()

            return HttpResponse("<h3>Data is saved successfully..</h3>")
        # if don't successied
    form = StudentForm()
    return render(request, 'forms/index.html' ,{'form': form})