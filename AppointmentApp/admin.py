from django.contrib import admin
from AppointmentApp.models import Appointment
# Register your models here.

#admin.site.register(Appointment)
@admin.register(Appointment)
class AppointmentAdminPerso(admin.ModelAdmin):
    list_display = (
    'id', 'reason', 'status',
    'duration_minutes', 'appointment_date',
    'doctor', 'patient',
    )
    list_filter = ('status', 'appointment_date') 
    list_editable = ('status',)