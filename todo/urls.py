from django.urls import path

from . import views

app_name = "todo"

urlpatterns = [
    path("",views.index, name='home'),
    path("todo/add",views.addTodo,name="addtodo"),
    path("todo/detail/<int:id>",views.details,name='details'),
    path('todo/delelte/<int:id>',views.delete,name="delete"),
    path('todo/edit/<int:id>',views.edit, name='edit')
]

handler404 = "Backend.views.page_not_found"