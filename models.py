from pydantic import BaseModel
from typing import Union

class LoginRequest(BaseModel):
    username: str
    password: Union[str, int]
    role: str

class SignupRequest(BaseModel):
    username: str
    password: Union[str, int]
    role: str