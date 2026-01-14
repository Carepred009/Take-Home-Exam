from django.shortcuts import render

from django.contrib.auth import authenticate, login, logout
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
#from .serializers import LoginSerializer

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
#from .serializers import RegisterSerializer

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Task


from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Task


from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
# Create your views here.

# Purpose: Display the landing page of the website.
def home(request):
    return render(request, 'home.html')

# Purpose: Allow new users to create an account using Django's built-in form.
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully!')
            return redirect('login')  # Redirect to your login page
    else:
        form = UserCreationForm()
    return render(request, 'registers.html', {'form': form})


# Purpose: Show all tasks belonging to the logged-in user AND handle creating new tasks.
@login_required
def task_list(request):
    # This filters tasks so only the logged-in user's tasks appear
    tasks = Task.objects.filter(user=request.user)
    return render(request, 'task.html', {'tasks': tasks})



# Purpose: Show all tasks belonging to the logged-in user AND handle creating new tasks.
@login_required
def task_list(request):
    # Find the specific task or show 404 error if not found


    if request.method == "POST":
        # Get data from the form
        title = request.POST.get('title')
        description = request.POST.get('description')

        # Check if the box was ticked (returns 'on' if checked)
        completed_status = request.POST.get('is_completed') == 'on'
        # Create the task and link it to the current user
        Task.objects.create(
            user=request.user,
            title=title,
            description=description,
            is_completed = completed_status  # Saves True or False to the DB
        )
        return redirect('task_list')

    # Get all tasks for the logged-in user
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'task.html', {'tasks': tasks})




# Purpose: Load a specific task and save any changes made to it.
@login_required
def update_task(request, pk):
    # Find the specific task or show 404 error if not found
    task = get_object_or_404(Task, id=pk, user=request.user)

    if request.method == "POST":
        # Update the fields with the new data from the form
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.is_completed = request.POST.get('is_completed') == 'on'

        task.save()  # Save changes to database
        return redirect('task_list')

    return render(request, 'update_task.html', {'task': task})



# Purpose: Remove a task from the database permanently.
@login_required
def delete_task(request, pk):
    task = get_object_or_404(Task, id=pk, user=request.user)
    task.delete()
    return redirect('task_list')


