
from django.db import models


class Hospital(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Department(models.Model):
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    avg_consultation_time = models.PositiveIntegerField(
        help_text="Average time in minutes", default=10
    )

    def __str__(self):
        return f"{self.name} - {self.hospital.name}"


class Doctor(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    name = models.CharField(max_length=150)
    specialty = models.CharField(max_length=150, blank=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    
class Appointment(models.Model):
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    patient_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    visit_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=10,
        choices=(('waiting','Waiting'),('served','Served')),
        default='waiting'
    )

    def queue_position(self):
        return Appointment.objects.filter(
            hospital=self.hospital,
            department=self.department,
            visit_date=self.visit_date,
            status='waiting',
            created_at__lt=self.created_at
        ).count() + 1
