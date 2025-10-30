import pytest
from django.urls import reverse
from rest_framework import status
from apps.users.models import UserProfile

@pytest.mark.django_db
class TestUserRegistration:
    def test_register_user_success(self, api_client):
        data = {
            'email': 'test@example.com',
            'username': 'testuser',
            'password': 'testpass123',
            'bio': 'Test bio'
        }
        
        response = api_client.post(reverse('register'), data)
        
        assert response.status_code == status.HTTP_201_CREATED
        assert 'tokens' in response.data
        assert UserProfile.objects.filter(user__email='test@example.com').exists()

    def test_register_duplicate_email(self, api_client, user):
        data = {
            'email': user.email,
            'username': 'newuser',
            'password': 'testpass123'
        }
        
        response = api_client.post(reverse('register'), data)
        
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'email' in response.data

@pytest.mark.django_db
class TestUserProfile:
    def test_get_user_profile(self, authenticated_client, user_with_profile):
        response = authenticated_client.get(
            reverse('user_profile', kwargs={'user_id': str(user_with_profile.id)})
        )
        
        assert response.status_code == status.HTTP_200_OK
        assert response.data['email'] == user_with_profile.email
        assert response.data['profile']['bio'] == 'Test bio'
