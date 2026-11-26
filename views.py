from django.shortcuts import render, redirect
from .models import Student, Marks


def add_student(request):
    error = None

    if request.method == "POST":
        roll = request.POST['roll']
        name = request.POST['name']
        age = request.POST['age']
        course = request.POST['course']

        if Student.objects.filter(roll=roll).exists():
            error = "This Roll Number already exists!"
        else:
            Student.objects.create(
                roll=roll,
                name=name,
                age=age,
                course=course
            )
            return redirect('/add_student/')

    return render(request, 'add_student.html', {'error': error})


def add_marks(request):
    error = None

    if request.method == "POST":
        roll = request.POST['roll']

        try:
            student = Student.objects.get(roll=roll)

            Marks.objects.update_or_create(
                student=student,
                defaults={
                    'telugu': request.POST['telugu'],
                    'english': request.POST['english'],
                    'maths': request.POST['maths'],
                    'science': request.POST['science'],
                }
            )

            return redirect('/add_marks/')

        except Student.DoesNotExist:
            error = "Student Roll Number not found!"

    return render(request, 'add_marks.html', {'error': error})


def view_student(request):
    student = None
    marks = None
    error = None

    if request.method == "POST":
        roll = request.POST['roll']

        try:
            student = Student.objects.get(roll=roll)
            marks = Marks.objects.filter(student=student).first()

        except Student.DoesNotExist:
            error = "Student not found!"

    return render(
        request,
        'view_student.html',
        {
            'student': student,
            'marks': marks,
            'error': error
        }
    )


def edit_student(request, roll):
    student = Student.objects.get(roll=roll)

    if request.method == "POST":
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.course = request.POST['course']

        student.save()

        return redirect('/view_student/')

    return render(request, 'edit_student.html', {'student': student})


def delete_student(request, roll):
    student = Student.objects.get(roll=roll)

    if request.method == "POST":
        student.delete()
        return redirect('/view_student/')

    return render(request, 'delete_student.html', {'student': student})