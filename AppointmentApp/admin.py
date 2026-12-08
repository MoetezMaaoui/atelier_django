
from django.contrib import admin
from django.utils import timezone
from AppointmentApp.models import Appointment


# Filtre personnalisé par date
class DateAppointmentFilter(admin.SimpleListFilter):

    title = 'Date de rendez-vous'
    parameter_name = 'appointment_period'

    def lookups(self, request, model_admin):
        return (
            ('today', 'Today'),
            ('upcoming', 'Upcoming'),
            ('past', 'Past'),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()

        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)

        elif self.value() == 'upcoming':
            return queryset.filter(appointment_date__date__gt=today)

        elif self.value() == 'past':
            return queryset.filter(appointment_date__date__lt=today)

        return queryset


# Action pour confirmer les rendez-vous
@admin.action(description='Confirmer')
def confirmed_appointment(modeladmin, request, queryset):
    queryset.update(status='confirmed')


# Personnalisation de Django Admin
@admin.register(Appointment)
class AppointmentAdminPerso(admin.ModelAdmin):

    actions = [confirmed_appointment]

    list_display = (
        'id',
        'reason',
        'status',
        'duration_minutes',
        'appointment_date',
        'doctor',
        'patient',
    )

    list_filter = (
        'status',
        DateAppointmentFilter,
    )

    list_editable = ('status',)
