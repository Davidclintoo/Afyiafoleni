from django.shortcuts import render, redirect, get_object_or_404
from .models import Appointment, Hospital, Department
from datetime import date


def home(request):
    hospitals = Hospital.objects.filter(is_active=True)
    return render(request, 'core/home.html', {'hospitals': hospitals})


def book(request):
    hospitals = Hospital.objects.filter(is_active=True)
    departments = Department.objects.all()

    if request.method == 'POST':
        hospital = get_object_or_404(Hospital, id=request.POST['hospital'])
        department = get_object_or_404(Department, id=request.POST['department'])

        appointment = Appointment.objects.create(
            hospital=hospital,
            department=department,
            patient_name=request.POST['name'],
            phone=request.POST['phone'],
            visit_date=date.today()
        )

        # SMS stub (Kenya-ready)
        print(
            f"SMS to {appointment.phone}: "
            f"You are booked at {hospital.name} ({department.name}). "
            f"Queue #{appointment.queue_position()}."
        )

        return redirect('/queue/?id=' + str(appointment.id))

    return render(
        request,
        'core/book.html',
        {
            'hospitals': hospitals,
            'departments': departments
        }
    )


def queue_status(request):
    appointment = get_object_or_404(Appointment, id=request.GET.get('id'))

    position = appointment.queue_position()
    avg_time = appointment.department.avg_consultation_time
    estimated_wait = position * avg_time

    return render(
        request,
        'core/queue.html',
        {
            'appointment': appointment,
            'position': position,
            'wait': estimated_wait
        }
    )
