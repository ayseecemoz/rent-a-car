from django.db import models

class Car(models.Model):
    plate_number=models.CharField(max_length=100)
    brand=models.CharField(max_length=100)
    model=models.CharField(max_length=100)
    year=models.SmallIntegerField()
    gear=models.CharField(max_length=50)
    rent_per_day=models.IntegerField()
    availability=models.BooleanField(default=True)

    def __str__(self):
        return f"{self.plate_number} - {self.brand} {self.model}"
 


