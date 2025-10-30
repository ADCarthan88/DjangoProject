from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Optional
import uuid

@dataclass
class DomainEvent:
    aggregate_id: str
    event_type: str
    timestamp: datetime
    correlation_id: Optional[str] = None

    def to_dict(self):
        return asdict(self)
    
@dataclass
class UserSessionStarted(DomainEvent):
    user_id: str
    session_id: str
    ip_address: str
    user_agent: str

    def __post_init__(self):
        self.event_type = 'user_session_started'

@dataclass
class PageViewed(DomainEvent):
    user_id: Optional[str]
    session_id: str
    page_url: str
    referrer: str

    def __post_init__(self):
        self.event_type = 'page_veiwed'

@dataclass
class UserEngagementCalculated(DomainEvent):
    user_id: str
    engagement_score: float
    calculation_method: str

    def __post_init__(self):
        self.event_type = 'user_engagement_calculated'