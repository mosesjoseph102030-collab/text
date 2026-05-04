from django.urls import path
from . import views

app_name = 'rituals'

urlpatterns = [
    path('', views.home, name='home'),
    path('quest/create/', views.create_quest, name='create_quest'),
    path('quest/<int:pk>/', views.quest_detail, name='quest_detail'),
    path('quest/<int:pk>/delete/', views.delete_quest, name='delete_quest'),
    path('task/<int:pk>/toggle/', views.toggle_task, name='toggle_task'),
]