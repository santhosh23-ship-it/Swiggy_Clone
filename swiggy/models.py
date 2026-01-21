from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

# Create your models here.

class foodCatogory(models.Model):
    name = models.CharField(max_length=200,null=False,blank=False)
    cat_img = models.ImageField(upload_to='static/img/cat',blank=False,null=False)
    food_img = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_created=True)

    def __str__(self):
        return self.name

class hotel(models.Model):
    name = models.CharField(max_length=200,null=False,blank=False)
    created_at = models.DateTimeField(auto_created=True)
    Address = models.TextField()
    rating = models.FloatField()
    city = models.CharField(max_length=200,null=False,blank=False)
    hotel_img = models.ImageField(upload_to='static/img/hotels', default="")
    
    def __str__(self) -> str:
        return self.name

class food(models.Model):
    name = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    catogory = models.ForeignKey(foodCatogory, on_delete=models.CASCADE)
    hotel_name = models.ForeignKey(hotel, on_delete=models.CASCADE)
    food_img = models.ImageField(upload_to='static/img/food')
    food_link = models.CharField(max_length=100)
    most_of = models.BooleanField(default=False)
    rating = models.FloatField()
    combo = models.BooleanField(default=False)
    price = models.FloatField()   # ✅ ADD THIS
    
    def __str__(self):
        return self.name


class CreateUserForm(UserCreationForm):
    class Meta:
        models = User
        fields = ['username','first_name','last_name','email','password']



class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    food = models.ForeignKey(food, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def total_price(self):
        return self.food.price * self.quantity
    


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    total_price = models.FloatField()
    payment_method = models.CharField(max_length=50)
    status = models.CharField(max_length=50, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    food = models.ForeignKey('Food', on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price = models.FloatField()

