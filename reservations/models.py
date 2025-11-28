from django.db import models
from cars.models import Car
from customers.models import Customer

class Reservation(models.Model):
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    car=models.ForeignKey(Car,on_delete=models.CASCADE)
    start_date=models.DateField()
    end_date=models.DateField()

    def __str__(self):
        return f"{self.customer}-{self.car} ({self.start_date}--{self.end_date})"


