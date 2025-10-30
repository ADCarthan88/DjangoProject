from dataclasses import dataclass, asdict, field
from datetime import datetime
from typing import Optional
import uuid

@dataclass
class DomainEvent:
    aggregate_id: str
    event_type: str = ""
    timestamp: datetime = field(default_factory=datetime.now)
    correlation_id: Optional[str] = None
    
    def to_dict(self):
        return asdict(self)

@dataclass
class UserSessionStarted(DomainEvent):
    user_id: str = ""
    session_id: str = ""
    ip_address: str = ""
    user_agent: str = ""
    
    def __post_init__(self):
        self.event_type = 'user_session_started'

@dataclass
class PageViewed(DomainEvent):
    session_id: str = ""
    page_url: str = ""
    referrer: str = ""
    user_id: Optional[str] = None
    
    def __post_init__(self):
        self.event_type = 'page_viewed'

@dataclass
class UserEngagementCalculated(DomainEvent):
    user_id: str = ""
    engagement_score: float = 0.0
    calculation_method: str = ""
    
    def __post_init__(self):
        self.event_type = 'user_engagement_calculated'