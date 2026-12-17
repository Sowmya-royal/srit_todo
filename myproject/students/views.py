from django.shortcuts import render, redirect
from .models import Student

def home(request):

    if request.method == 'POST':
        name = request.POST['name']
        roll_no = request.POST['roll_no']

        Student.objects.create(
            name=name,
            roll_no=roll_no
        )

        return redirect('home')

    students = Student.objects.all()

    return render(request, 'students/index.html',
                  {'students': students})
