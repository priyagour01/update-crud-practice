from django.shortcuts import render , redirect , get_object_or_404
from .models import Student
from django.contrib import messages

# Create your views here.

# READ + SEARCH
def student_list(req):
    query = req.GET.get('q', '')
    if query:
        students = Student.objects.filter(name__icontains=query) | Student.objects.filter(course__icontains=query)
    else:
        students = Student.objects.all()
    return render(req, 'student_list.html', {'students': students, 'query': query})

# CREATE
def add_student(req):
    if req.method == 'POST':
        name = req.POST.get('name')
        email = req.POST.get('email')
        age = req.POST.get('age')
        course = req.POST.get('course')

        if Student.objects.filter(email=email).exists():
            messages.error(req, "This email is already registered!")
            return redirect('add_student')

        Student.objects.create(name=name, email=email, age=age, course=course)
        messages.success(req, "Student added successfully!")
        return redirect('student_list')

    return render(req, 'add_student.html')

# UPDATE
def update_student(req, id):
    student = get_object_or_404(Student, id=id)
    if req.method == 'POST':
        student.name = req.POST['name']
        student.email = req.POST['email']
        student.age = req.POST['age']
        student.course = req.POST['course']
        student.save()
        messages.success(req, "Student updated successfully!")
        return redirect('student_list')
    return render(req, 'update_student.html', {'student': student})

# DELETE
def delete_student(req, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    messages.success(req, "Student deleted successfully!")
    return redirect('student_list')
