from dataclasses import dataclass
from typing import List, Optional
from django.contrib.auth import get_user_model
from django.core.cache import cache
from .models import UserProfile

User = get_user_model()

@dataclass
class UserQuery:
    user_id: Optional[str] = None
    email: Optional[str] = None

class UserQueryHandler:
    def get_user_by_id(self, user_id: str) -> Optional[User]:
        cache_key = f"user:{user_id}"
        user = cache.get(cache_key)
        
        if not user:
            try:
                user = User.objects.select_related('profile').get(id=user_id)
                cache.set(cache_key, user, 300)  # 5 min cache
            except User.DoesNotExist:
                return None
                
        return user
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        try:
            return User.objects.select_related('profile').get(email=email)
        except User.DoesNotExist:
            return None
    
    def get_active_users(self) -> List[User]:
        return User.objects.filter(is_active=True).select_related('profile')