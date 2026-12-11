from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import DetailView, ListView

from AccountApp.models import Doctor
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

    return render(request, 'AccountApp/doctor_detail.html',  {
        'doctor': doctor,
    })
#================CBV: Classe générique=====
class list_doctors_view(ListView):
    model=Doctor
    template_name="AccountApp/list_doctors.html"
    context_object_name = "doctorslist"


class details_doctors_view(DetailView):
    model=Doctor
    template_name='AccountApp/doctor_detail.html'
    context_object_name = "doctor"