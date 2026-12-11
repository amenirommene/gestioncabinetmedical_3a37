from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils import timezone
def validate_future_date(value):
    if value < timezone.now():
        raise ValidationError("The date cannot be in the past.")

class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELLED = 'CANCELLED', 'Annulé'

    doctor = models.ForeignKey('AccountApp.Doctor', on_delete=models.CASCADE,
                               related_name='appointments')
    patient = models.ForeignKey('AccountApp.Patient', on_delete=models.CASCADE,
                                related_name='appointments')
    appointment_date = models.DateTimeField(validators=[validate_future_date])
    duration_minutes = models.PositiveIntegerField(default=30)
    reason = models.TextField()
    prescription = models.FileField(
        upload_to='prescriptions/', blank=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])])
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['appointment_date']
        constraints = [
            models.UniqueConstraint(fields=['doctor', 'appointment_date'],
                                    name='unique_doctor_appointment_date'),
        ]

    def __str__(self):
        if not self.appointment_date:
            return 'Nouveau rendez-vous'
        when = timezone.localtime(self.appointment_date).strftime('%d/%m/%Y %H:%M')
        return f"{self.patient} - {self.doctor} - {when}"
