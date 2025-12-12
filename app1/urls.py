from django.contrib import admin
from django.urls import path,include
from.views import product,allproduct

urlpatterns = [
    path('products/',view=allproduct,name='allproduct'),
    path('products/<int:pk>',view=product,name='single product')
    
]
