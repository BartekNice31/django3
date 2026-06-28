from django.db import models


# Create your models here.
class Booking(models.Model):
   first_name = models.CharField(max_length=200)    
   last_name = models.CharField(max_length=200)
   guest_number = models.IntegerField()
   comment = models.CharField(max_length=1000)

   def __str__(self):
      return self.first_name + ' ' + self.last_name


# Add code to create Menu model
class Menu(models.Model):
   name=models.CharField(max_length=255)
   price=models.IntegerField()
   description=models.CharField(max_length=1000,default='')
   def __str__(self):
      return f"{self.name}"
   
class Drink(models.Model):
   name=models.CharField(max_length=255)
   price=models.IntegerField()
   is_cooled=models.BooleanField()

   def __str__(self):
      return f"DRINK: {self.name} {self.price} is cooled: {self.is_cooled}"