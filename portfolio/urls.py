from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('contact/', views.contact, name='contact'),

    # Login
    path('dashboard/login/', views.dashboard_login, name='dashboard_login'),
    path('dashboard/logout/', views.dashboard_logout, name='dashboard_logout'),

    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Profile
    path('dashboard/profile/', views.profile_edit, name='profile_edit'),

    # Projects
    path('dashboard/projects/', views.project_list, name='project_list'),
    path('dashboard/projects/add/', views.project_add, name='project_add'),
    path('dashboard/projects/<int:pk>/edit/', views.project_edit, name='project_edit'),
    path('dashboard/projects/<int:pk>/delete/', views.project_delete, name='project_delete'),

    # Skills
    path('dashboard/skills/', views.skill_list, name='skill_list'),
    path('dashboard/skills/add/', views.skill_add, name='skill_add'),
    path('dashboard/skills/<int:pk>/delete/', views.skill_delete, name='skill_delete'),
    path('project/<int:pk>/', views.project_detail, name='project_detail'),
    # Messages
    path('dashboard/messages/', views.message_list, name='message_list'),
    path('dashboard/messages/<int:pk>/delete/', views.message_delete, name='message_delete'),
]