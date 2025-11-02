from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)  
    sku = models.CharField(max_length=50, unique=True) 
    description = models.TextField(blank=True, null=True)  
    image = models.ImageField(upload_to="products/")  
    
    price = models.DecimalField(max_digits=10, decimal_places=2)  
    old_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)  
    
    rating = models.FloatField(default=0.0) 
    reviews_count = models.PositiveIntegerField(default=0)  



    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
