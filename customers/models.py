from django.db import models

class Customer(models.Model):
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=50)
    email=models.EmailField(unique=True)
    phone=models.CharField()
    driver_license_number=models.CharField(max_length=10)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
