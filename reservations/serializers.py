from rest_framework import serializers
from .models import Reservation

class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = '__all__'

    def validate(self, data):
        car = data['car']
        start_date = data['start_date']
        end_date = data['end_date']


        if not car.availability:
            raise serializers.ValidationError("Bu araç şu an hizmet dışıdır")

       
        if end_date < start_date:
            raise serializers.ValidationError("Bitiş tarihi, başlangıç tarihinden önce olamaz")

        conflicts = Reservation.objects.filter(
            car=car,
            start_date__lt=end_date,
            end_date__gt=start_date
        )

       
        if self.instance:
            conflicts = conflicts.exclude(id=self.instance.id)

        if conflicts.exists():
            raise serializers.ValidationError("Bu araç belirtilen tarihlerde zaten rezerve edilmiştir")

        return data       
        