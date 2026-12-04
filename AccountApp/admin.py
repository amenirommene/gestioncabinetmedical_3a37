from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from AccountApp.models import Specialty, User, Doctor, Patient
# Register your models here.
@admin.register(Specialty)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('name',)
    ordering = ('-name',)
    search_fields = ('name',)

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # qu'est ce que je veux remplir lors de l'ajout
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations personnelles', {'fields': ('first_name', 'last_name', 'email')}),
    )
    list_display = ('email', 'username', 'first_name', 'last_name', )

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Comptes', {'fields': ('username', 'licence_number', 'phone',)}),
        ('Médecin', {'fields': ('specialities',)}),
    )
    list_display = ('username','last_name','first_name','licence_number', 'phone')
    search_fields = ('username','license_number', 'last_name', 'first_name')
    list_filter = ('specialities',) 
    ordering = ('last_name',)
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    fieldsets = (
            ('Comptes', {'fields': ('username', 'national_id', 'phone_number','birth_date',)}),
           
        )
    list_display = ('username','last_name','first_name','national_id', 'phone_number')
    search_fields = ('username','national_id', 'last_name', 'first_name')
    ordering = ('last_name',)

