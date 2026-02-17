"""Request models for Courier API."""
from dataclasses import dataclass
from typing import Optional


@dataclass
class CreateCourierRequest:
    login: Optional[str] = None
    password: Optional[str] = None
    firstName: Optional[str] = None

    def to_dict(self):
        return {k: v for k, v in {
            'login': self.login,
            'password': self.password,
            'firstName': self.firstName
        }.items() if v is not None}


@dataclass
class LoginCourierRequest:
    login: str = ""
    password: str = ""

    def to_dict(self):
        return {
            'login': self.login,
            'password': self.password
        }
