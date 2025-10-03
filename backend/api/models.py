from django.db import models

class Hospital(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=255)
    code = models.CharField(max_length=10, unique=True)

    latitude = models.FloatField(null=True, blank=True)   # ✅ Added for map support
    longitude = models.FloatField(null=True, blank=True)  # ✅ Added for map support

    def __str__(self):
        return f"{self.name} ({self.code})"

class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    disease_en = models.CharField(max_length=100)
    disease_ka = models.CharField(max_length=100)
    unique_code = models.CharField(max_length=10, unique=True)
    hospital = models.ForeignKey(Hospital, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.name} - {self.unique_code}"

class Disease(models.Model):
    name = models.CharField(max_length=100, unique=True)
    hospitals = models.ManyToManyField(Hospital, related_name='diseases')

    def __str__(self):
        return self.name

class Alert(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='alerts')
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE, related_name='alerts')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Alert for {self.patient.name} at {self.hospital.name} on {self.timestamp.strftime('%Y-%m-%d %H:%M')}"
