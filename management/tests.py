from django.test import TestCase
from django.urls import reverse
from .models import Student, Teacher, Course

class ManagementSystemTests(TestCase):

    def setUp(self):
        self.teacher = Teacher.objects.create(
            first_name="John",
            last_name="Doe",
            email="john@example.com",
            specialization="Math"
        )
        self.student = Student.objects.create(
            first_name="Jane",
            last_name="Smith",
            email="jane@example.com",
            date_of_birth="2010-01-01"
        )
        self.course = Course.objects.create(
            name="Algebra",
            code="MATH101",
            teacher=self.teacher
        )

    def test_dashboard_view(self):
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Dashboard")
        self.assertEqual(response.context['student_count'], 1)

    def test_student_list_view(self):
        response = self.client.get(reverse('student_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Jane")
        self.assertContains(response, "Smith")

    def test_teacher_list_view(self):
        response = self.client.get(reverse('teacher_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "John")
        self.assertContains(response, "Doe")

    def test_course_list_view(self):
        response = self.client.get(reverse('course_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Algebra")
