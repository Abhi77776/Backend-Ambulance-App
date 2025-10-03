from django.contrib import admin
from .models import Hospital, Patient, Disease, Alert  # ✅ Ensure all models are imported

# Customize Hospital Admin
@admin.register(Hospital)
class HospitalAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'location', 'latitude', 'longitude')
    search_fields = ('name', 'code', 'location')

# Customize Patient Admin
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('name', 'unique_code', 'age', 'disease_en', 'hospital')
    search_fields = ('name', 'unique_code', 'disease_en')

# Customize Disease Admin
@admin.register(Disease)
class DiseaseAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

# Customize Alert Admin
@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ('patient', 'hospital', 'timestamp')
    list_filter = ('hospital', 'timestamp')
    search_fields = ('patient__name', 'hospital__name')
