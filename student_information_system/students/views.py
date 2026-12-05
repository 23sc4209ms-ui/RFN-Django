from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_http_methods
from django.core.paginator import Paginator

from .forms import StudentForm, TeacherForm
from .models import Student, Teacher

def student_update(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':

        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'students/student_form.html',
        {
            'form': form,
            'title': 'Update Student',
            'submit_label': 'Save Changes',
        }
    )


def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(
        request,
        'students/student_form.html',
        {'form': form, 'title': 'Add Student', 'submit_label': 'Add Student'},
    )


@require_http_methods(['GET', 'POST'])
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(
        request,
        'students/student_confirm_delete.html',
        {'student': student}
    )


def student_list(request):
    selected_course = request.GET.get('course', '').strip()
    students = Student.objects.order_by('student_id')
    if selected_course:
        students = students.filter(course=selected_course)

    courses = (
        Student.objects.order_by()
        .values_list('course', flat=True)
        .distinct()
        .order_by('course')
    )
    page_obj = Paginator(students, 10).get_page(request.GET.get('page'))
    return render(
        request,
        'students/student_list.html',
        {
            'students': page_obj.object_list,
            'page_obj': page_obj,
            'courses': courses,
            'selected_course': selected_course,
        },
    )


def teacher_list(request):
    teachers = Teacher.objects.order_by('teacher_id')
    page_obj = Paginator(teachers, 10).get_page(request.GET.get('page'))
    return render(
        request,
        'students/teacher_list.html',
        {'teachers': page_obj.object_list, 'page_obj': page_obj},
    )


def teacher_create(request):
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('teacher_list')
    else:
        form = TeacherForm()
    return render(
        request,
        'students/teacher_form.html',
        {'form': form, 'title': 'Add Teacher', 'submit_label': 'Add Teacher'},
    )


def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            return redirect('teacher_list')
    else:
        form = TeacherForm(instance=teacher)
    return render(
        request,
        'students/teacher_form.html',
        {
            'form': form,
            'title': 'Update Teacher',
            'submit_label': 'Save Changes',
        },
    )


@require_http_methods(['GET', 'POST'])
def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        teacher.delete()
        return redirect('teacher_list')
    return render(
        request,
        'students/teacher_confirm_delete.html',
        {'teacher': teacher},
    )

