from django.shortcuts import render, redirect
import calendar
from datetime import datetime
from .models import Todo

def calendar_view(request):
    now = datetime.now()
    year = now.year
    month = now.month
    day = now.day

    cal = calendar.HTMLCalendar(calendar.MONDAY)
    html_cal = cal.formatmonth(year, month)
    html_cal = html_cal.replace(f'>{day}<', f' style="background:yellow;font-weight:bold">{day}<')

    # Задачи на этот месяц
    todos = Todo.objects.filter(date__year=year, date__month=month)
    
    if request.method == 'POST':
        task = request.POST.get('task')
        todo_date = request.POST.get('date')
        Todo.objects.create(task=task, date=todo_date)
        return redirect('/')

    return render(request, 'calendar.html', {
        'calendar': html_cal,
        'todos': todos,
        'today': now.date()
    })

def complete_todo(request, todo_id):
    todo = Todo.objects.get(id=todo_id)
    todo.completed = not todo.completed
    todo.save()
    return redirect('/')

def delete_todo(request, todo_id):
    Todo.objects.get(id=todo_id).delete()
    return redirect('/')