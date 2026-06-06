from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/create/', views.create_entry, name='create_entry'),
    path('dashboard/<int:pk>/edit/', views.edit_entry, name='edit_entry'),
    path('dashboard/<int:pk>/delete/', views.delete_entry, name='delete_entry'),
]
