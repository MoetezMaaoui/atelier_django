from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from.models import Doctor, Patient, User, Speciality 
# Register your models here.



@admin.register(User)
class UserAdminPerso(admin.ModelAdmin):
    list_display = ('id', 'username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('id',)


@admin.register(Speciality)
class SpecialityAdminPerso(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Doctor)
class DoctorAdminPerso(UserAdmin):
    list_display = (
        'id', 'username', 'first_name', 'last_name',
        'lisence_number', 'phone_number', 'email', 'is_active',
    )
    list_filter = ('specialties', 'is_active')
    search_fields = ('username', 'first_name', 'last_name', 'lisence_number', 'phone_number')
    filter_horizontal = ('specialties', 'groups', 'user_permissions')
    ordering = ('id',)

    fieldsets = UserAdmin.fieldsets + (
        ('Informations médecin', {
            'fields': ('lisence_number', 'phone_number', 'specialties'),
        }),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations médecin', {
            'fields': ('lisence_number', 'phone_number', 'specialties'),
        }),
    )

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
            super().save_model(request, obj, form, change)


@admin.register(Patient)
class PatientAdminPerso(UserAdmin):
    list_display = (
        'id', 'username', 'first_name', 'last_name',
        'national_id', 'phone', 'birth_date', 'is_active',
    )
    list_filter = ('birth_date', 'is_active')
    search_fields = ('username', 'first_name', 'last_name', 'national_id', 'phone')
    date_hierarchy = 'birth_date'
    ordering = ('id',)

    fieldsets = UserAdmin.fieldsets + (
        ('Informations patient', {
            'fields': ('national_id', 'phone', 'birth_date'),
        }),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations patient', {
            'fields': ('national_id', 'phone', 'birth_date'),
        }),
    )