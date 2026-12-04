from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def bonjour(request,name):
    return HttpResponse(f"Bonjour, {name}!")

def list_doctors(request):
    from AccountApp.models import Doctor
    doctors = Doctor.objects.all()
    return render(request, 'AccountApp/list_doctors.html', {'var1': 'ahmed', 'var2': 'ali', 'var3': 'mohamed', 'doctorslist': doctors})

def doctor_detail(request, doctor_id):
    from AccountApp.models import Doctor
    doctor = Doctor.objects.get(id=doctor_id)
    context = {
        'doctor': doctor,
    }
    return render(request, 'AccountApp/doctor_detail.html', context)