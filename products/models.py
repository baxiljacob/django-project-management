from django.db import models

# Create your models here.

from django.db import models


class Product(models.Model):

    product_name = models.CharField(
        max_length=200,
        verbose_name="Product Name"
    )

    category = models.CharField(
        max_length=100,
        verbose_name="Category"
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Price"
    )

    quantity = models.PositiveIntegerField(
        verbose_name="Quantity"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.product_name

    class Meta:
        ordering = ['product_name']
        verbose_name = "Product"
        verbose_name_plural = "Products"
