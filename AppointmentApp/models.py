from django.db import models

class Appointment(models.model):
    reason = models.TextField()
    prescription = models.Filefield(
        blanc=True
        upload_to='prescriptions/',

    )
class Status(models.TextField):
    PANDING="PENDING","en attents"
    CONFIRMED="CONFIRMED","confirmed"
    CONCELLED="CANCELED","Annuler"
    status = models.CharField(max_length=10,choices=status.choices,defaults=Status.PENDING)
    duration_minutes = models.PositiveIntegerField(default=30)
    Create_at= models.DateTimeField(auto_now_add=True)
    updated_at= models.DateTimeField(auto_now_add=True)
    appointment_date = models.DateTimeField()
    Doctor = models.ForeignKey(Doctor)
    # Patient = models.ForeignKey("AccountApp.Patient", on_delete=models.CASCADE, related_name="appointments")
    Patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="appointments")
    

 
# Create your models here.
