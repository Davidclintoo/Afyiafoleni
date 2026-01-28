
from django.contrib import admin
from .models import Hospital, Department, Doctor, Appointment


@admin.register(Hospital)
class HospitalAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name', 'location')


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'hospital', 'avg_consultation_time')
    list_filter = ('hospital',)
    search_fields = ('name',)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialty', 'department', 'is_available')
    list_filter = ('department', 'is_available')
    search_fields = ('name', 'specialty')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'patient_name',
        'phone',
        'hospital',
        'department',
        'visit_date',
        'status',
        'created_at',
    )
    list_filter = ('hospital', 'department', 'visit_date', 'status')
    search_fields = ('patient_name', 'phone')
    ordering = ('created_at',)

