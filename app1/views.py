from django.shortcuts import render, get_object_or_404, redirect
from .models import Student
from django.utils.text import slugify

def student_list(request):
    students = Student.objects.all()
    return render(request, 'app/index.html', {'odamlar': students})

def student_create(request):
    if request.method == "POST":
        name = request.POST.get('name')
        surename = request.POST.get('surename')
        age = request.POST.get('age')
        email = request.POST.get('email')
        bio = request.POST.get('bio')
        picture = request.FILES.get('picture')

        Student.objects.create(
            name=name, surename=surename, age=age,
            email=email, bio=bio, picture=picture
        )
        return redirect('list')
    return render(request, 'app/user.create.html')

def student_update(request, slug):
    student = get_object_or_404(Student, slug=slug)
    if request.method == "POST":
        student.name = request.POST.get('name')
        student.surename = request.POST.get('surename')
        student.age = request.POST.get('age')
        student.email = request.POST.get('email')
        student.bio = request.POST.get('bio')
        student.slug = slugify(f"{student.name}-{student.surename}")

        if request.FILES.get('picture'):
            student.picture = request.FILES.get('picture')

        student.save()
        return redirect('list')
    return render(request, 'app/user.update.html', {'student': student})

def student_delete(request, slug):
    student = get_object_or_404(Student, slug=slug)
    student.delete()
    return redirect('list')