from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Student
from .forms import StudentForm
from django.contrib import messages

@login_required
def home(request):

    query = request.GET.get('q')

    if query:
        students = Student.objects.filter(name__icontains=query)
    else:
        students = Student.objects.all()

    return render(request, 'students/index.html', {
        'students': students
    })

@login_required
def add_student(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully!')
            return redirect('home')

    else:
        form = StudentForm()

    return render(request, 'students/add_student.html', {
        'form': form
    })

@login_required
def update_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            messages.success(request,'Student updated successfully!')
            return redirect('home')

    else:
        form = StudentForm(instance=student)

    return render(request, 'students/update_student.html', {
        'form': form
    })

@login_required
def delete_student(request, id):

    student = Student.objects.get(id=id)

    student.delete()
    messages.success(request, 'Student deleted successfully!')
    return redirect('home')