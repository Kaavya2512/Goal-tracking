from django.urls import path
from . import views

urlpatterns = [
    path('', views.goal_list, name='goal_list'),
    path('create/', views.goal_create, name='goal_create'),
    path('<int:id>/', views.goal_detail, name='goal_detail'),
    path('<int:id>/add-milestone/', views.add_milestone, name='add_milestone'),
    path('<int:id>/complete-milestone/', views.complete_milestone, name='complete_milestone'),
    path('badges/', views.badges, name='badges'),
]