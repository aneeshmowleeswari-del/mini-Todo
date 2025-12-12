from django.shortcuts import render,get_object_or_404
from rest_framework.response import Response 
from rest_framework.decorators import api_view
from rest_framework import status
from django.http import HttpResponse


from .models import Product
from .serializers import Productserializer




@api_view(['GET','POST'])
# get all product list
def allproduct(request):
    if request.method =='GET':
        pro=Product.objects.all()
        serializer=Productserializer(pro,many=True)
        return Response(serializer.data)
    elif request.method =='POST':
        serializer=Productserializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"Product Created Successfully"},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)



@api_view(['GET','PUT','DELETE'])
# get single product list
def product(request,pk):
    pro=get_object_or_404(Product,id=pk)
    if request.method =='GET':
        serializer=Productserializer(pro,many=False)
        return Response(serializer.data)
    elif request.method =='PUT':
        serializer=Productserializer(pro,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"Product edited successfully"},status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    elif request.method =='DELETE':
        pro.delete()
        return HttpResponse('\allproduct')