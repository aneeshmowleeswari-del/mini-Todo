from rest_framework.response import Response 
from rest_framework.decorators import api_view
from rest_framework import status
from .models import Todo
from .serializers import Todoserializer

@api_view(['GET','POST'])
def todo_list(request):
    if request.method == "GET":
        todos = Todo.objects.all()
        serializer = Todoserializer(todos, many=True)
        return Response(serializer.data)
    
    elif request.method == "POST":
        serializer = Todoserializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response("Data Added", status=201)
        return Response(serializer.errors, status=400)
@api_view(['GET','PUT','PATCH','DELETE'])
def todo_detail(request, pk):
    todo = Todo.objects.get(id=pk)
    if request.method == "GET":
        serializer = Todoserializer(todo)
        return Response(serializer.data)
    

    elif request.method == "PUT":
        serializer = Todoserializer(todo, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response("Todo fully updated.")
        return Response(serializer.errors, status=400)
    
  
    elif request.method == "PATCH":
        serializer = Todoserializer(todo, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response("Todo partially updated.")
        return Response(serializer.errors, status=400)
    
    
    elif request.method == "DELETE":
        todo.delete()
        return Response("Todo deleted.", status=204)



# {
#   "username": "mowli",
#   "password": "1234"
# }

    


