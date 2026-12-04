
from django.urls import path
from . import views


urlpatterns = [
 path('bonjour/<str:name>/', views.bonjour, name='bonjour'), 
 path('doctors/', views.list_doctors, name='list_doctors'),  
 path('doctors/details/<int:doctor_id>/', views.doctor_detail, name='doctor_detail'),
]
