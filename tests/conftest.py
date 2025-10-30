import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from apps.users.models import UserProfile
import factory

User = get_user_model()

class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User
    
    email = factory.Sequence(lambda n: f"user{n}@example.com")
    username = factory.Sequence(lambda n: f"user{n}")
    is_active = True

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def user():
    return UserFactory()

@pytest.fixture
def authenticated_client(api_client, user):
    api_client.force_authenticate(user=user)
    return api_client

@pytest.fixture
def user_with_profile(user):
    UserProfile.objects.create(user=user, bio="Test bio")
    return user
