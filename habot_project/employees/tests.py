from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from .models import Employee

class EmployeeTests(APITestCase):
    
    def setUp(self):
        # 1. Create a temporary user in the test database for authentication 
        self.user = User.objects.create_user(username='test_admin', password='password123')
        
        # 2. Authenticate the API Client (Required for Token-Based Auth) 
        # This simulates a user providing a valid JWT token
        self.client.force_authenticate(user=self.user)
        
        # 3. Define common URLs using the 'name' from your urls.py
        # This ensures modularity if you change URL paths later 
        self.list_create_url = reverse('employee-list')  # Points to /api/employees/
        
        # 4. Prepare a reusable "Valid Payload" for testing 
        self.valid_data = {
            "name": "Arjun Sharma",
            "email": "arjun@gmail.com",
            "department": "Engineering",
            "role": "Python Developer"
        }
        
    def test_create_employee_success(self):
        """Verify 201 Created for valid POST """
        response = self.client.post(self.list_create_url, self.valid_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_create_employee_duplicate_email(self):
        """Verify 400 Bad Request for duplicate email """
        self.client.post(self.list_create_url, self.valid_data, format='json')
        response = self.client.post(self.list_create_url, self.valid_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_get_employee_not_found(self):
        """Verify 404 Not Found for invalid IDs """
        url = reverse('employee-detail', args=[9999])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_employee_pagination(self):
        """Verify results are limited to 10 per page """
        for i in range(11):
            Employee.objects.create(name=f"User {i}", email=f"user{i}@test.com")
        response = self.client.get(self.list_create_url)
        self.assertEqual(len(response.data['results']), 10)

    def test_delete_employee_success(self):
        """Verify 204 No Content on successful deletion """
        emp = Employee.objects.create(**self.valid_data)
        url = reverse('employee-detail', args=[emp.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

   