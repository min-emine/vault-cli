from dataclasses import dataclass, asdict
from datetime import datetime
import uuid

@dataclass
class Task:
    content: str
    priority: str = "Medium"  
    is_done: bool = False
    created_at: str = None
    id: str = None

    def __post_init__(self):
        if self.id is None:
            self.id = str(uuid.uuid4())[:8]  
        if self.created_at is None:
            self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    def to_dict(self):
        """JSON'a kaydetmek için sözlük yapısına çevirir."""
        return asdict(self)