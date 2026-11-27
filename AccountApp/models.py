from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError

# Create your models here.
def validate_past_date(value):
    if value > timezone.now().date():
        raise ValidationError("The date cannot be in the future.")
    
class Specialty(models.Model):
    name = models.CharField(max_length=100)
    class Meta:
        verbose_name = "Spécialité"
        verbose_name_plural = "Spécialités"
class User(AbstractUser):
    # Add any additional fields you want for the user model
    class Meta:
            verbose_name = "Utilisateur"
            verbose_name_plural = "Utilisateurs"
class Doctor(User):
    # Add any additional fields specific to doctors
    licence_number = models.CharField(max_length=6, unique=True, validators=[MinLengthValidator(6)])
    specialities = models.ManyToManyField(Specialty, related_name='doctors')
    phone = models.CharField(max_length=8, validators=[RegexValidator(r'^\d{8}$')])
    class Meta:
            verbose_name = "Docteur"
            verbose_name_plural = "Docteurs"
class Patient(User):
    national_id = models.CharField(max_length=8, unique=True, validators=[RegexValidator(r'^\d{8}$')])
    phone_number = models.CharField(max_length=8, validators=[RegexValidator(r'^\d{8}$')])
    birth_date = models.DateField(validators=[validate_past_date])
    class Meta:
            verbose_name = "Patient"
            verbose_name_plural = "Patients"