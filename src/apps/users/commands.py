from dataclasses import dataclass
from typing import Optional
from django.contrib.auth import get_user_model
from .models import UserProfile

User = get_user_model()

@dataclass
class CreateUserCommand:
    email: str
    username: str
    password: str
    bio: Optional[str] = None

@dataclass
class UpdateUserProfileCommand:
    user_id: str
    bio: Optional[str] = None
    preferences: Optional[dict] = None

class UserCommandHandler:
    def handle_create_user(self, command: CreateUserCommand) -> User:
        user = User.objects.create_user(
            email=command.email,
            username=command.username,
            password=command.password
        )
        
        UserProfile.objects.create(
            user=user,
            bio=command.bio or ""
        )
        
        return user

    def handle_update_profile(self, command: UpdateUserProfileCommand):
        profile = UserProfile.objects.get(user_id=command.user_id)
        
        if command.bio is not None:
            profile.bio = command.bio
        if command.preferences is not None:
            profile.preferences = command.preferences
            
        profile.save()
        return profile