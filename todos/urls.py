from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter






urlpatterns = [
    path('alltodos/', views.todo_list),             # FBV GET all / POST new
    path('onetodo/<int:pk>/', views.todo_detail),   # FBV GET, PUT, PATCH, DELETE
   
   

    
    
]
