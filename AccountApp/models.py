
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator


class User(AbstractUser):
    pass


class Speciality(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name


class Doctor(User):
    lisence_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)]
    )

    phone_number = models.CharField(
        max_length=8,
        validators=[
            RegexValidator(
                r"^\d{8}$",
                message="Le numéro de téléphone doit contenir 8 chiffres."
            )
        ]
    )

    specialties = models.ManyToManyField(
        'Speciality',
        related_name='doctors'
    )

    class Meta:
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'


class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True
    )

    phone = models.CharField(
        max_length=8,
        validators=[
            RegexValidator(
                r"^\d{8}$",
                message="Le numéro de téléphone doit contenir 8 chiffres."
            )
        ]
    )

    birth_date = models.DateField()

    class Meta:
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'
