from django.urls import path
from . import views


urlpatterns = [
    path("task_list/" , views.task_list , name="index"),
    path("add_task/" , views.add_task , name="add_task")
]

# 127.0.0.1:8000/app/task_list/