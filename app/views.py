from django.shortcuts import render , redirect
from .models import Task
# Create your views here.

"""
GET -> get data 
POST -> Add data
UPDATE -> update data
DELETE -> delete data

"""


def task_list(request):
    task = Task.objects.all()
    context = {"tasks" : task}
    return render(request , "tasks/task_list.html" , context)

def add_task(request):
    if request.method == "POST":
        task_title = request.POST.get("title")
        Task.objects.create(title=task_title)
        return redirect("index")
    return render(request , "tasks/add_task.html")
    

