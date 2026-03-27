from pydantic import BaseModel, EmailStr, Field # This is a Pydantic model that defines the structure of the data for user creation and response. It includes fields for email and password, with email being validated as an email string.

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6, max_length=72)

class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6, max_length=72)
