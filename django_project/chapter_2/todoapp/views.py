from urllib import request

from django.http import Http404
from django.shortcuts import render
from todoapp.models import Todo

def todo_list(request):
    todo_list = Todo.objects.all().values_list('id', 'title')
    result = [{'id': todo[0], 'title': todo[1]} for i, todo in enumerate(todo_list)]

    return render(request, 'todo_list.html', {'data': result})

def todo_info(request, todo_id):
    try:
        todo = Todo.objects.get(id=todo_id)
        info = {
            'title': todo.title,
            'description': todo.description,
            'start_date': todo.start_date,
            'end_date': todo.end_date,
            'is_completed': todo.is_complete,
        }

        return render(request, 'todo_info.html', {'data': info})
    except Todo.DoesNotExist:
        raise Http404('todo does not exist')


"""
from django.shortcuts import render

# Create your views here.
def todo_list(request):
    return render(request, 'todoapp/todo_list.html')

def todo_info(request, todo_id):
    return render(request, 'todoapp/todo_info.html', {'todo_id': todo_id})
"""