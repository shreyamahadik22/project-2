from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import StudentEntity


class StudentApiTests(APITestCase):
    def setUp(self):
        self.student = StudentEntity.objects.create(
            name='Ada Lovelace',
            email='ada@example.com',
            course='Computer Science',
            age=36,
        )

    def test_list_students(self):
        response = self.client.get(reverse('student-list'))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_create_student(self):
        response = self.client.post(
            reverse('student-list'),
            {
                'name': 'Grace Hopper',
                'email': 'grace@example.com',
                'course': 'Computer Science',
                'age': 85,
            },
            format='json',
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(
            StudentEntity.objects.filter(email='grace@example.com').exists()
        )
