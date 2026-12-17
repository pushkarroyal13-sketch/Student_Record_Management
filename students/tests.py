from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from .models import Student


class StudentViewsTests(TestCase):
    def setUp(self):
        self.admin_user = get_user_model().objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(self.admin_user)
        self.student = Student.objects.create(
            roll_number='R001',
            student_name='Alice Smith',
            age=20,
            gender='Female',
            department='Computer Science',
            email='alice@example.com',
            phone='1234567890',
            marks='85.50',
        )

    def test_list_and_search_students(self):
        response = self.client.get(reverse('student_list'), {'q': 'alice'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Alice Smith')

    def test_add_student_uses_valid_form(self):
        response = self.client.post(reverse('add_student'), {
            'roll_number': 'R002',
            'student_name': 'Bob Jones',
            'age': 21,
            'gender': 'Male',
            'department': 'Physics',
            'email': 'bob@example.com',
            'phone': '0987654321',
            'marks': '90.25',
        })
        self.assertRedirects(response, reverse('student_list'))
        self.assertTrue(Student.objects.filter(roll_number='R002').exists())

    def test_edit_student_updates_record(self):
        response = self.client.post(
            reverse('edit_student', args=[self.student.id]),
            {
                'roll_number': 'R001',
                'student_name': 'Alice Updated',
                'age': 22,
                'gender': 'Female',
                'department': 'Mathematics',
                'email': 'alice.updated@example.com',
                'phone': '1111111111',
                'marks': '95.00',
            },
        )
        self.assertRedirects(response, reverse('student_list'))
        self.student.refresh_from_db()
        self.assertEqual(self.student.student_name, 'Alice Updated')

    def test_delete_requires_post(self):
        get_response = self.client.get(
            reverse('delete_student', args=[self.student.id])
        )
        self.assertEqual(get_response.status_code, 200)
        self.assertTrue(Student.objects.filter(id=self.student.id).exists())

        post_response = self.client.post(
            reverse('delete_student', args=[self.student.id])
        )
        self.assertRedirects(post_response, reverse('student_list'))
        self.assertFalse(Student.objects.filter(id=self.student.id).exists())


class AdminLoginTests(TestCase):
    def test_student_pages_require_login(self):
        response = self.client.get(reverse('student_list'))
        self.assertRedirects(response, reverse('login') + '?next=/')

    def test_admin_can_log_in(self):
        get_user_model().objects.create_superuser(
            username='superadmin',
            email='superadmin@example.com',
            password='test-password',
        )
        response = self.client.post(reverse('login'), {
            'username': 'superadmin',
            'password': 'test-password',
        })
        self.assertRedirects(response, reverse('student_list'))


class NavigationTests(TestCase):
    def setUp(self):
        self.admin_user = get_user_model().objects.create_superuser(
            username='navigationadmin',
            email='navigation@example.com',
            password='test-password',
        )
        self.client.force_login(self.admin_user)
        self.student = Student.objects.create(
            roll_number='NAV001',
            student_name='Navigation Student',
            age=20,
            gender='Other',
            department='Testing',
            email='navigation@example.com',
            phone='1234567890',
            marks='88.00',
        )

    def test_dashboard_navigation_links_return_success(self):
        urls = [
            reverse('student_list'),
            reverse('add_student'),
            reverse('edit_student', args=[self.student.id]),
            reverse('delete_student', args=[self.student.id]),
        ]
        for url in urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
