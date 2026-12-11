from AppointmentApp import views
from django.urls import path


urlpatterns = [
    path('list/', views.AppointmentListView.as_view(), name='appointment_list'),
    path('add/', views.add_appointment_view.as_view(), name='add_appointment'),
    path('update/<int:pk>', views.update_appointment_view.as_view(), name='update_appointment'),
]
