from django.urls import reverse
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from rest_framework import status
from .models import Patient, Doctor, PatientDoctorMapping

class AuthTests(APITestCase):
    def test_register_and_login(self):
        url = reverse('auth_register')
        data = {'username':'testuser','email':'test@example.com','password':'pass1234'}
        r = self.client.post(url, data, format='json')
        self.assertEqual(r.status_code, status.HTTP_201_CREATED)
        # login
        url = reverse('token_obtain_pair')
        r2 = self.client.post(url, {'username':'testuser','password':'pass1234'}, format='json')
        self.assertEqual(r2.status_code, status.HTTP_200_OK)
        self.assertIn('access', r2.data)

class PatientDoctorTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='u1', password='pass1234')
        self.client.login(username='u1', password='pass1234')  # sessions for simplicity
        # create doctor
        self.doc = Doctor.objects.create(first_name='Doc', email='doc@example.com')

    def test_patient_create_and_assign(self):
        # create patient via API using JWT
        # obtain token
        token_resp = self.client.post(reverse('token_obtain_pair'), {'username':'u1','password':'pass1234'}, format='json')
        token = token_resp.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        p_resp = self.client.post('/api/patients/', {'first_name':'P1'}, format='json')
        self.assertEqual(p_resp.status_code, status.HTTP_201_CREATED)
        patient_id = p_resp.data['id']
        # assign doctor
        map_resp = self.client.post('/api/mappings/', {'patient':patient_id, 'doctor': self.doc.id}, format='json')
        self.assertEqual(map_resp.status_code, status.HTTP_201_CREATED)
