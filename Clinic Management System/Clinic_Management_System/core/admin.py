from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Doctor, Patient, Appointment, Treatment, MedicalRecord, Invoice

class DoctorInline(admin.StackedInline):
    model = Doctor
    can_delete = False
    verbose_name_plural = 'Doctor Profile'

class CustomUserAdmin(UserAdmin):
    inlines = (DoctorInline,)
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_doctor', 'is_staff_member', 'is_staff')
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('is_doctor', 'is_staff_member')}),
    )

class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'date', 'time', 'status')
    list_filter = ('status', 'date', 'doctor')
    search_fields = ('patient__name', 'doctor__user__username')

class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'total_amount', 'paid_amount', 'status', 'date_issued')
    list_filter = ('status', 'date_issued')

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Doctor)
admin.site.register(Patient)
admin.site.register(Appointment, AppointmentAdmin)
admin.site.register(Treatment)
admin.site.register(MedicalRecord)
admin.site.register(Invoice, InvoiceAdmin)
