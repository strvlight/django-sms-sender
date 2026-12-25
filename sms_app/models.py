from django.db import models

class SMSLog(models.Model):
    phone = models.CharField(max_length=20)
    message = models.CharField(max_length=160)
    status = models.CharField(max_length=10)
    created = models.DateTimeField(auto_now_add=True)
