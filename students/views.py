from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator


# Read
@login_required

def student_list(request):

    query = request.GET.get('q')

    if query:
        students = Student.objects.filter(
            name__icontains=query
        )
    else:
        students = Student.objects.all()

    paginator = Paginator(students, 5)

    page_number = request.GET.get('page')

    students = paginator.get_page(page_number)

    return render(
        request,
        'students/list.html',
        {'students': students}
    )


# Create
@login_required
def student_create(request):
    form = StudentForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect("list")

    return render(request, "students/form.html", {"form": form})

# Update
@login_required
def student_update(request, id):
    student = get_object_or_404(Student, id=id)

    form = StudentForm(request.POST or None, instance=student)

    if form.is_valid():
        form.save()
        return redirect("list")

    return render(request, "students/form.html", {"form": form})

# Delete
@login_required
def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect("list")







@login_required

def dashboard(request):

    total_students = Student.objects.count()

    mca_students = Student.objects.filter(
        course__icontains="MCA"
    ).count()

    bca_students = Student.objects.filter(
        course__icontains="BCA"
    ).count()

    recent_students = Student.objects.order_by('-id')[:5]

    context = {
        "total_students": total_students,
        "mca_students": mca_students,
        "bca_students": bca_students,
        "recent_students": recent_students,
    }

    return render(
        request,
        "students/dashboard.html",
        context
    )