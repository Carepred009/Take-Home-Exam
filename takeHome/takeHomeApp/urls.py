from django.urls import path, include
#from .views import     LoginView, LogoutView, ProfileView  #RegisterView,

from . import views
from django.contrib.auth import views as auth_views

from django.views.generic import TemplateView
urlpatterns = [

    path('', views.home, name='home'),

    #url path for registration http://localhost:8000/register/
    path('register/', views.register, name='register'),  #not DRF

    # It looks for a template at 'registration/login.html' by default
    # url path for registration http://localhost:8000/login/
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),

    # url path for registration http://localhost:8000/logout/
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    #Display the list of task
# url path for registration http://localhost:8000/task/
    path('tasks/', views.task_list, name='task_list'),

    # url path for registration http://localhost:8000/update/1/
    path('update/<int:pk>/', views.update_task, name='update_task'),
    # url path for registration http://localhost:8000/delete/1/
   path('delete/<int:pk>/', views.delete_task, name='delete_task'),


]


