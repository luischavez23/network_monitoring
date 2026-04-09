from django.db import models

class Device(models.Model):
    username = models.CharField(max_length=30)
    hostname = models.CharField(max_length=100)
    ip = models.GenericIPAddressField()
    serial = models.CharField(max_length=100)
    location = models.CharField(max_length=100, blank=True, null=True)
    last_seen = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Host {self.hostname} - ({self.ip})"
    