from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator,MaxLengthValidetors,RegexValidetors 
from django.utils import timezone
from django.exeptions import ValidationError
# Create your models here.

class User(AbstractUser):
    pass

class specialite(models.model):
    name=models.CharField(max_length=255)
    Create_at= models.DateTimeField(auto_now_add=True)
    updated_at= models.DateTimeField(auto_now_add=True)


class Doctor(User):
    license_number = models.CharField(max_length=6, unique=True,validators=[MinLengthValidator(6).MaxLengthValidetors(6)])
    phone = models.CharField(max_length=8)
    Create_at= models.DateTimeField(auto_now_add=True)
    updated_at= models.DateTimeField(auto_now_add=True)
    specialites = models.ManyToManyField(
        "Speciality"
        related_name="doctors",
        )
  
number_validator = RegexValidetors(
    regex=r'^\d(8)$'
    message="NATIONNEL ID MUST BE 8 DIGITS"
)
def validate_birth_date(v):
    if v>=timezone.localdate():
        raise ValidationError ('a date denaissenee est invalde')
class Patient(User):
    natl_id = models.CharField(max_length=8, unique=True,validators=[number_validator])
    phone = models.CharField(max_length=8,validators=[number_validator])
    birth_date = models.DateField()
    Create_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)
   



