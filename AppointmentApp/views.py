from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView

from AppointmentApp.forms import AppointmentForm
from AppointmentApp.models import Appointment

# Create your views here.

class AppointmentListView(ListView):
    queryset = Appointment.objects.filter(status='CANCELLED').order_by('appointment_date')
    template_name = 'AppointmentApp/appointment_list.html'
    context_object_name = 'appointments'
    
class add_appointment_view(CreateView):
    model=Appointment
    template_name="AppointmentApp/add_appointment.html"
    #fields=["patient","doctor","appointment_date","status", "reason"]
    form_class=AppointmentForm
    success_url=reverse_lazy("appointment_list")

class update_appointment_view(UpdateView):
    model=Appointment
    template_name="AppointmentApp/add_appointment.html"
    #fields=["patient","doctor","appointment_date","status", "reason"]
    form_class=AppointmentForm
    success_url=reverse_lazy("appointment_list")   
