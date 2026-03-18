from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Robot:
    id: str
    name: str
    ip: str
    username: str
    key_path: str


@dataclass
class RobotResult:
    Robot
    status: str
    state: str
    error: Optional[None]
    timestamp: datetime = None
