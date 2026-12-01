from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .forms import TaskForm
from .models import Task


def task_list(request):
    q = request.GET.get("q", "").strip()

    tasks = Task.objects.all()

    if q:
        tasks = tasks.filter(title__icontains=q)

    return render(request, "tasks/task_list.html", {"tasks": tasks, "q": q})


def task_create(request):
    form = TaskForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Task created.")
        return redirect("tasks:list")

    return render(request, "tasks/task_form.html", {"form": form, "title": "New task"})


def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    form = TaskForm(request.POST or None, instance=task)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Task updated.")
        return redirect("tasks:list")

    return render(request, "tasks/task_form.html", {"form": form, "title": "Edit task"})

@require_POST
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_done = not task.is_done
    task.save(update_fields=["is_done"])

    return redirect("tasks:list")

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        task.delete()
        messages.warning(request, "Task deleted.")
        return redirect("tasks:list")

    return render(request, "tasks/task_confirm_delete.html", {"task": task})