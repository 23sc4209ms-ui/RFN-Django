from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Student, Teacher


class StudentCrudTests(TestCase):
    def test_create_form_does_not_prepopulate_shared_default_email(self):
        response = self.client.get(reverse('student_create'))
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'value="example@gmail.com"')

    def test_create_update_and_delete_generates_student_id(self):
        create_response = self.client.post(
            reverse('student_create'),
            {
                'name': 'Alex Student',
                'age': 18,
                'course': 'Computer Science',
                'email': 'alex.student@example.com',
                'year_level': 1,
            },
        )

        self.assertRedirects(create_response, reverse('student_list'))
        student = Student.objects.get(email='alex.student@example.com')
        self.assertRegex(
            student.student_id,
            rf'^{timezone.localdate().year % 100:02d}-SC-\d{{4,}}$',
        )

        update_response = self.client.post(
            reverse('student_update', args=[student.pk]),
            {
                'name': 'Alex Updated',
                'age': 19,
                'course': 'Information Technology',
                'email': 'alex.student@example.com',
                'year_level': 2,
            },
        )
        self.assertRedirects(update_response, reverse('student_list'))
        student.refresh_from_db()
        self.assertEqual(student.name, 'Alex Updated')
        self.assertEqual(student.course, 'Information Technology')

        self.client.get(reverse('student_delete', args=[student.pk]))
        delete_response = self.client.post(reverse('student_delete', args=[student.pk]))
        self.assertRedirects(delete_response, reverse('student_list'))
        self.assertFalse(Student.objects.filter(pk=student.pk).exists())


class StudentListTests(TestCase):
    def setUp(self):
        for index in range(11):
            Student.objects.create(
                name=f'Science Student {index}',
                age=18,
                course='Computer Science',
                email=f'science{index}@example.com',
                year_level=1,
            )
        for index in range(2):
            Student.objects.create(
                name=f'Business Student {index}',
                age=19,
                course='Business',
                email=f'business{index}@example.com',
                year_level=1,
            )

    def test_course_filter_is_preserved_across_ten_item_pages(self):
        first_page = self.client.get(
            reverse('student_list'),
            {'course': 'Computer Science', 'page': 1},
        )
        self.assertEqual(first_page.status_code, 200)
        self.assertEqual(len(first_page.context['students']), 10)
        self.assertEqual(first_page.context['page_obj'].paginator.count, 11)

        second_page = self.client.get(
            reverse('student_list'),
            {'course': 'Computer Science', 'page': 2},
        )
        self.assertEqual(len(second_page.context['students']), 1)
        self.assertTrue(
            all(
                student.course == 'Computer Science'
                for student in second_page.context['students']
            )
        )


class TeacherCrudTests(TestCase):
    def test_teacher_create_update_and_delete(self):
        create_response = self.client.post(
            reverse('teacher_create'),
            {
                'name': 'Jamie Teacher',
                'email': 'jamie.teacher@example.com',
                'subject_department': 'Mathematics',
                'contact_number': '+1 555 0100',
            },
        )
        self.assertRedirects(create_response, reverse('teacher_list'))

        teacher = Teacher.objects.get(email='jamie.teacher@example.com')
        self.assertRegex(
            teacher.teacher_id,
            rf'^{timezone.localdate().year % 100:02d}-TC-\d{{4,}}$',
        )

        update_response = self.client.post(
            reverse('teacher_update', args=[teacher.pk]),
            {
                'name': 'Jamie Updated',
                'email': 'jamie.teacher@example.com',
                'subject_department': 'Science',
                'contact_number': '+1 555 0101',
            },
        )
        self.assertRedirects(update_response, reverse('teacher_list'))
        teacher.refresh_from_db()
        self.assertEqual(teacher.name, 'Jamie Updated')
        self.assertEqual(teacher.subject_department, 'Science')

        self.client.get(reverse('teacher_delete', args=[teacher.pk]))
        delete_response = self.client.post(reverse('teacher_delete', args=[teacher.pk]))
        self.assertRedirects(delete_response, reverse('teacher_list'))
        self.assertFalse(Teacher.objects.filter(pk=teacher.pk).exists())
