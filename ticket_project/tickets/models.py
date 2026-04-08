from tabnanny import verbose
from django.db import models


class FlightResult(models.Model):
    airline = models.CharField(max_length=100, verbose_name="Aviaşirkət")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Qiymet")
    departure_time = models.CharField(max_length=50,  verbose_name="Flight")
    link = models.URLField(verbose_name="Bilet Linki")
    from_city = models.CharField(max_length=100, verbose_name="Haradan",  default="Baku")
    to_city = models.CharField(max_length=100,  verbose_name="Haraya",  default="Istanbul")
    target_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Hedef Qiymet",  null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def is_deal(self):
        if self.target_price and self.price <= self.target_price:
            return True 
        return False 

    def __str__(self):
        return f"{self.from_city} -> {self.to_city}: {self.airline} - {self.price} AZN"


