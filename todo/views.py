from django.shortcuts import render,get_object_or_404,redirect
from django.urls import reverse
from django.contrib import messages

from .models import Todo
# Create your views here.
def index(request):
    todo_list = Todo.objects.all()
    context = {
        'todos':todo_list
    }
    return render(request, 'todo/index.html',context)

def addTodo(request):
    if request.method == "POST":
        title = request.POST['title']
        todomsg = request.POST['msg']

        if(title.strip() == "" or todomsg.strip() == ""):
            context = {
                "error_message":"All fields are required"
            }
            return render(request,'todo/addtodo.html', context)
        
        Todo.objects.create(title=title,todomsg=todomsg)
        
        context = {
            "success":"Todo added successfully."
        }
        return render(request,'todo/addtodo.html',context)
        

        
    return render(request,'todo/addtodo.html')

def details(request,id):
    todo = get_object_or_404(Todo,pk=id)
    return render(request, 'todo/detail.html', {'todo':todo})

def delete(request,id):
    todo = get_object_or_404(Todo,pk=id)
    if(todo):

        todo.delete()
        messages.success(request,'Todo deleted successfully')
        return redirect("todo:home")
    
def edit(request,id):
    todo = get_object_or_404(Todo,pk=id)
    
    if(request.method == 'POST'):
        todo.title = request.POST['title']
        todo.todomsg = request.POST['msg']

        todo.save()
        messages.success(request,"Todo updated")
        return redirect("todo:home")

    
    return render(request,'todo/edit.html', {'todo':todo})

    

def page_not_found(request, exception):
    return render(request, '404.html', status=404) 