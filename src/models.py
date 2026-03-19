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
    robot: Robot
    status: str
    state: Optional[str] = None
    error: Optional[str] = None
    timestamp: Optional[datetime] = None
