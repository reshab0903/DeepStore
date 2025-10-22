from django.db import models

class Product(models.Model):
    UNIT_CHOICES = [
        ('kg', 'Kilogram'),
        ('litre', 'Litre'),
        ('dozen', 'Dozen'),
        ('piece', 'Piece'),
        ('pack', 'Pack'),
        ('carton', 'Carton'),
        ('chain', 'Chain')
    ]

    name = models.CharField(max_length=200, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=10, choices=UNIT_CHOICES)
    is_featured = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} ({self.unit}) - ₹{self.price}"
