from django.db import models

# Create your models here.
class Product(models.Model):
    name=models.CharField(max_length=50)
    des=models.TextField()
    price=models.IntegerField()
    stock=models.PositiveIntegerField()

    def __str__(self):
        return self.name
    

    # {
    #     "name" : "apple"
    #     "des": "jfhiwhufgyew"
    #     "price" :45
    #     "stock":567
    # }