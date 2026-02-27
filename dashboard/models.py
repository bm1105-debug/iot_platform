import uuid
from django.db import models
from django.contrib.auth.models import User

class Device(models.Model):
    device_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    name = models.CharField(max_length=200)
    api_key = models.CharField(max_length=100)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)  # ← Added null=True, blank=True
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} ({self.device_id})"

class Variable(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE, related_name='variables')
    name = models.CharField(max_length=100)
    unit = models.CharField(max_length=50, blank=True)
    
    class Meta:
        unique_together = ('device', 'name')
    
    def __str__(self):
        return f"{self.device.name} - {self.name}"

class DataPoint(models.Model):
    variable = models.ForeignKey(Variable, on_delete=models.CASCADE, related_name='datapoints')
    value = models.FloatField()
    timestamp = models.DateTimeField()
    
    class Meta:
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"{self.variable.name}: {self.value} at {self.timestamp}"

class Dashboard(models.Model):
    name = models.CharField(max_length=200)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

class Widget(models.Model):
    WIDGET_TYPES = [
        ('line', 'Line Chart'),
        ('bar', 'Bar Chart'),
        ('gauge', 'Gauge'),
        ('value', 'Value Display'),
    ]
    
    dashboard = models.ForeignKey(Dashboard, on_delete=models.CASCADE, related_name='widgets')
    variable = models.ForeignKey(Variable, on_delete=models.CASCADE)
    widget_type = models.CharField(max_length=20, choices=WIDGET_TYPES)
    title = models.CharField(max_length=200)
    position = models.IntegerField(default=0)
    
    def __str__(self):
        return f"{self.title} ({self.widget_type})"
