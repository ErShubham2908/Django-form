# Complete Guide: Creating Forms in Django

## Table of Contents
1. [Project Setup](#project-setup)
2. [Step 1: Create Models](#step-1-create-models)
3. [Step 2: Create Forms](#step-2-create-forms)
4. [Step 3: Create Views](#step-3-create-views)
5. [Step 4: Create Templates](#step-4-create-templates)
6. [Step 5: Register Models in Admin](#step-5-register-models-in-admin)
7. [Step 6: Configure URLs](#step-6-configure-urls)
8. [Step 7: Run Migrations](#step-7-run-migrations)
9. [Complete Example](#complete-example)

---

## Project Setup

### Create a Django Project
```bash
django-admin startproject projectname
cd projectname
```

### Create a Django App
```bash
python manage.py startapp appname
```

### Add App to INSTALLED_APPS
Edit `projectname/settings.py`:
```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'appname',  # Add your app here
]
```

---

## Step 1: Create Models

Models represent your database tables. Create them in `appname/models.py`:

```python
from django.db import models

class Student(models.Model):
    stu_name = models.CharField(max_length=100, null=False, blank=False)
    stu_marks = models.IntegerField(null=False, blank=False)
    stu_email = models.EmailField(null=False, blank=False)
    stu_phone = models.CharField(max_length=10, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.stu_name
    
    class Meta:
        verbose_name = "Student"
        verbose_name_plural = "Students"
        ordering = ['-created_at']
```

### Model Field Types
- `CharField` - Text field (limited length)
- `IntegerField` - Whole numbers
- `EmailField` - Email addresses
- `DateField` - Dates
- `DateTimeField` - Dates and times
- `BooleanField` - True/False values
- `DecimalField` - Decimal numbers
- `TextField` - Long text

### Field Options
- `null=False` - Field cannot be NULL in database
- `blank=False` - Field is required in forms
- `max_length=100` - Maximum character length
- `auto_now_add=True` - Auto set on creation
- `default=value` - Set default value
- `unique=True` - Value must be unique

---

## Step 2: Create Forms

Forms are created in `appname/forms.py` for user input:

```python
from django import forms
from .models import Student

# Method 1: Using Django Form (Simple)
class StudentForm(forms.Form):
    stu_name = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter student name'
        })
    )
    stu_marks = forms.IntegerField(
        required=True,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter marks'
        })
    )
    stu_email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter email'
        })
    )

# Method 2: Using ModelForm (Recommended - Auto generates from Model)
class StudentModelForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['stu_name', 'stu_marks', 'stu_email', 'stu_phone']
        widgets = {
            'stu_name': forms.TextInput(attrs={'class': 'form-control'}),
            'stu_marks': forms.NumberInput(attrs={'class': 'form-control'}),
            'stu_email': forms.EmailInput(attrs={'class': 'form-control'}),
            'stu_phone': forms.TextInput(attrs={'class': 'form-control'}),
        }
```

### Form Widget Types
- `TextInput` - Single line text
- `Textarea` - Multiple line text
- `EmailInput` - Email field
- `NumberInput` - Number field
- `DateInput` - Date picker
- `CheckboxInput` - Checkbox
- `Select` - Dropdown

---

## Step 3: Create Views

Views handle the business logic. Edit `appname/views.py`:

```python
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import StudentForm, StudentModelForm
from .models import Student

# Method 1: Using Django Form
def student_form_view(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            # Get cleaned data
            name = form.cleaned_data['stu_name']
            marks = form.cleaned_data['stu_marks']
            email = form.cleaned_data['stu_email']
            
            # Create object in database
            Student.objects.create(
                stu_name=name,
                stu_marks=marks,
                stu_email=email
            )
            
            return redirect('student_list')  # Redirect after success
    else:
        form = StudentForm()
    
    return render(request, 'forms/student_form.html', {'form': form})

# Method 2: Using ModelForm (Recommended)
def student_model_form_view(request):
    if request.method == 'POST':
        form = StudentModelForm(request.POST)
        if form.is_valid():
            form.save()  # Automatically saves to database
            return redirect('student_list')
    else:
        form = StudentModelForm()
    
    return render(request, 'forms/student_form.html', {'form': form})

# View all students
def student_list_view(request):
    students = Student.objects.all()
    return render(request, 'forms/student_list.html', {'students': students})

# View single student
def student_detail_view(request, pk):
    student = Student.objects.get(id=pk)
    return render(request, 'forms/student_detail.html', {'student': student})

# Update student
def student_update_view(request, pk):
    student = Student.objects.get(id=pk)
    if request.method == 'POST':
        form = StudentModelForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_detail', pk=pk)
    else:
        form = StudentModelForm(instance=student)
    
    return render(request, 'forms/student_form.html', {'form': form})

# Delete student
def student_delete_view(request, pk):
    student = Student.objects.get(id=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    
    return render(request, 'forms/student_confirm_delete.html', {'student': student})
```

---

## Step 4: Create Templates

Create HTML templates in `templates/forms/` directory:

### Form Template (`student_form.html`)
```html
<!DOCTYPE html>
<html>
<head>
    <title>Student Form</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0/dist/css/bootstrap.min.css">
</head>
<body>
<div class="container mt-5">
    <div class="row">
        <div class="col-md-6">
            <h2>Student Registration Form</h2>
            <form method="POST">
                {% csrf_token %}
                
                <!-- Display form errors -->
                {% if form.non_field_errors %}
                    <div class="alert alert-danger">
                        {{ form.non_field_errors }}
                    </div>
                {% endif %}
                
                <!-- Display each field -->
                {% for field in form %}
                    <div class="mb-3">
                        {{ field.label_tag }}
                        {{ field }}
                        {% if field.errors %}
                            <div class="text-danger">
                                {{ field.errors }}
                            </div>
                        {% endif %}
                    </div>
                {% endfor %}
                
                <button type="submit" class="btn btn-primary">Submit</button>
                <a href="{% url 'student_list' %}" class="btn btn-secondary">Cancel</a>
            </form>
        </div>
    </div>
</div>
</body>
</html>
```

### List Template (`student_list.html`)
```html
<!DOCTYPE html>
<html>
<head>
    <title>Students List</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0/dist/css/bootstrap.min.css">
</head>
<body>
<div class="container mt-5">
    <h2>All Students</h2>
    <a href="{% url 'student_form' %}" class="btn btn-primary mb-3">Add New Student</a>
    
    {% if students %}
    <table class="table table-striped">
        <thead>
            <tr>
                <th>Name</th>
                <th>Marks</th>
                <th>Email</th>
                <th>Actions</th>
            </tr>
        </thead>
        <tbody>
            {% for student in students %}
            <tr>
                <td>{{ student.stu_name }}</td>
                <td>{{ student.stu_marks }}</td>
                <td>{{ student.stu_email }}</td>
                <td>
                    <a href="{% url 'student_detail' student.id %}" class="btn btn-info btn-sm">View</a>
                    <a href="{% url 'student_update' student.id %}" class="btn btn-warning btn-sm">Edit</a>
                    <a href="{% url 'student_delete' student.id %}" class="btn btn-danger btn-sm">Delete</a>
                </td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
    {% else %}
    <p>No students found. <a href="{% url 'student_form' %}">Add one now!</a></p>
    {% endif %}
</div>
</body>
</html>
```

---

## Step 5: Register Models in Admin

Edit `appname/admin.py` to display models in Django Admin:

```python
from django.contrib import admin
from .models import Student

# Basic Registration
admin.site.register(Student)

# Advanced Registration with Customization
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['stu_name', 'stu_marks', 'stu_email', 'created_at']
    list_filter = ['created_at', 'stu_marks']
    search_fields = ['stu_name', 'stu_email']
    ordering = ['-created_at']
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('stu_name', 'stu_email', 'stu_phone')
        }),
        ('Academic Information', {
            'fields': ('stu_marks',)
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
```

---

## Step 6: Configure URLs

### App URLs (`appname/urls.py`)
```python
from django.urls import path
from . import views

urlpatterns = [
    path('form/', views.student_model_form_view, name='student_form'),
    path('list/', views.student_list_view, name='student_list'),
    path('<int:pk>/', views.student_detail_view, name='student_detail'),
    path('<int:pk>/update/', views.student_update_view, name='student_update'),
    path('<int:pk>/delete/', views.student_delete_view, name='student_delete'),
]
```

### Project URLs (`projectname/urls.py`)
```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('student/', include('appname.urls')),  # Include app URLs
]
```

---

## Step 7: Run Migrations

Migrations sync your models with the database:

```bash
# Create migration files
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate

# Create superuser for admin
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

Then access:
- Form: `http://localhost:8000/student/form/`
- Student List: `http://localhost:8000/student/list/`
- Admin Panel: `http://localhost:8000/admin/`

---

## Complete Example

### File Structure
```
myproject/
├── manage.py
├── myproject/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── students/
│   ├── models.py        ✓ Step 1
│   ├── forms.py         ✓ Step 2
│   ├── views.py         ✓ Step 3
│   ├── admin.py         ✓ Step 5
│   ├── urls.py          ✓ Step 6
│   └── migrations/
└── templates/
    └── forms/
        ├── student_form.html        ✓ Step 4
        ├── student_list.html        ✓ Step 4
        └── student_detail.html      ✓ Step 4
```

### Key Points to Remember

1. **Models** - Define data structure
2. **Forms** - Create user input forms (use ModelForm when possible)
3. **Views** - Handle request/response logic
4. **Templates** - Display HTML to users
5. **Admin** - Register models for admin panel access
6. **URLs** - Map URLs to views
7. **Migrations** - Sync database with models

### Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Model not showing in admin | Register it in `admin.py` |
| Form not working | Check `csrf_token` in template |
| Page not found | Check URL configuration |
| Database not updating | Run `python manage.py migrate` |
| Form validation fails | Check field requirements in model |

---

## Best Practices

✅ **DO:**
- Use `ModelForm` for simpler code
- Always include `{% csrf_token %}` in forms
- Use `instance` parameter for updates
- Validate data in views
- Use `redirect()` after successful POST

❌ **DON'T:**
- Manually create objects when ModelForm can do it
- Forget migrations
- Skip registering models in admin
- Use GET for form submissions
- Trust unvalidated user input

---

## Useful Django Commands

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Start development server
python manage.py runserver

# Access Django shell
python manage.py shell

# Create new app
python manage.py startapp appname

# Collect static files
python manage.py collectstatic
```

---

Generated: April 2026
