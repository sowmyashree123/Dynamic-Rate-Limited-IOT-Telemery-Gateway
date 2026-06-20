from django.db import models


class DeviceData(models.Model):
    device_id = models.CharField(max_length=100)
    alert = models.CharField(max_length=50, default="NORMAL")
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.device_id


class Alert(models.Model):
    device_id = models.CharField(max_length=100)
    temperature = models.FloatField()
    status = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.device_id} - {self.status}"