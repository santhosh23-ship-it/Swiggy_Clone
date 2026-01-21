from django.contrib import admin
from .models import food,foodCatogory,hotel, Cart
# Register your models here.


class foodview(admin.ModelAdmin):
    list_display = ('name','catogory','rating','combo','food_img')


admin.site.register(food,foodview)
admin.site.register(foodCatogory)
admin.site.register(hotel)
admin.site.register(Cart)


