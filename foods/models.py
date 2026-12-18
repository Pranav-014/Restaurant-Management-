from django.db import models
from django.core.validators import MinValueValidator

# Create your models here.

class Food(models.Model):
    name=models.CharField(max_length=100)
    category=models.CharField(
        max_length=20,
        choices=[
            ('Starter','Starter'),
            ('Main','Main'),
            ('Course','Course'),
            ('Dessert','Dessert'),
            ('Beverages','Beverages'),
        ]
    )
    description=models.CharField(max_length=200)
    food_type=models.CharField(
        max_length=10,
        choices=[
            ('Veg','Veg'),
            ('Non-Veg','Non-veg')
        ]
    )
    price=models.DecimalField(max_digits=10,decimal_places=2,validators=[MinValueValidator(0.01)])
    avilability=models.BooleanField(default=True)
    def __str__(self):
        return self.name