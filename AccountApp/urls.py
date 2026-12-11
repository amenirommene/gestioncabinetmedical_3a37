
from django.urls import path
from . import views


urlpatterns = [
 path('bonjour/<str:name>/', views.bonjour, name='bonjour'), 
 path('doctors/', views.list_doctors, name='list_doctors'),  
 path('doctors/details/<int:doctor_id>/', views.doctor_detail, name='doctor_detail'),
 path('doctors/listview/',views.list_doctors_view.as_view(),name="list_view_doctor"),
 path('doctors/detailsview/<int:pk>',views.details_doctors_view.as_view(),name="details_view_doctor")
]
