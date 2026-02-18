from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    description = models.TextField(blank=True)
    seller = models.CharField(max_length=200, blank=True)
    color = models.CharField(max_length=50, blank=True)
    product_dimensions = models.CharField(max_length=100, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title