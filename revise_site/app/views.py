
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def add_student(request):
    if request.method == "POST":
        Student.objects.create(
            first_name = request.POST.get('first_name'),
            last_name = request.POST.get('last_name'),
            email = request.POST.get('email'),
            dob = request.POST.get('dob'),
            age = request.POST.get('age'),

        )

        return redirect('add_student') 

    students =  Student.objects.all()

    return render(request, "website/home.html" ,{'students':students})


   

def delete_student(request, id):
    student = get_object_or_404(Student, id= id)
    student.delete()
    return redirect('add_student')



def update_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.first_name = request.POST.get('first_name')
        student.last_name = request.POST.get('last_name')
        student.email = request.POST.get('email')
        student.dob = request.POST.get('dob')
        student.age = request.POST.get('age')
        student.save()

        return redirect('add_student')

    return render(request, 'website/update_student.html', {'student': student})